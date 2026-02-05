import json
import re
import urllib.parse
from datetime import datetime, timezone

import requests
from osint_red_team_agent.agents.base import BaseAgent

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
REQUEST_TIMEOUT = 12


class OpenAIOSINTAgent(BaseAgent):
    def __init__(self, name, domain, guardrails, execution_mode):
        super().__init__(
            name=name,
            domain=domain,
            guardrails=guardrails,
            execution_mode=execution_mode,
        )

    # ------------------------------------------------------------------
    # Main dispatcher
    # ------------------------------------------------------------------
    def run(self, target):
        if not self.guardrails.is_domain_allowed(self.domain):
            return []
        if not target.consent:
            return []

        dispatch = {
            "social_media":     self._search_social,
            "business_filings": self._search_business,
            "courts":           self._search_courts,
            "licenses":         self._search_licenses,
            "property_records": self._search_property,
        }

        search_fn = dispatch.get(self.domain)
        if not search_fn:
            return []

        try:
            findings = search_fn(target.full_name)
        except Exception as e:
            findings = [f"Search error: {e}"]

        return [{
            "source": self.domain,
            "agent": self.name,
            "target": target.full_name,
            "findings": findings,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }]

    # ------------------------------------------------------------------
    # Generic JSON-API helper
    # Returns parsed JSON on success, None on any failure.
    # ------------------------------------------------------------------
    @staticmethod
    def _json_get(url, params=None, headers=None, timeout=REQUEST_TIMEOUT):
        try:
            resp = requests.get(
                url,
                params=params,
                headers=headers or HEADERS,
                timeout=timeout
            )
            resp.raise_for_status()
            return resp.json()
        except Exception:
            return None

    # ==================================================================
    # 1. SOCIAL MEDIA
    #    APIs: GitHub users, npm registry
    # ==================================================================
    def _search_social(self, name: str) -> list:
        results = []
        first, *rest = name.split()
        last = rest[0] if rest else ""

        # ---- GitHub: user search ----
        data = self._json_get(
            "https://api.github.com/search/users",
            params={"q": name, "per_page": 5},
            headers={**HEADERS, "Accept": "application/vnd.github.v3+json"}
        )
        if data and data.get("items"):
            results.append("── GitHub User Matches ──")
            for u in data["items"][:5]:
                login = u.get("login", "")
                results.append(
                    f"  Username  : {login}\n"
                    f"  Profile   : https://github.com/{login}\n"
                    f"  Bio       : {u.get('bio') or 'No bio listed'}\n"
                    f"  Location  : {u.get('location') or 'Not listed'}\n"
                    f"  Public Repos : {u.get('public_repos', 0)}\n"
                    f"  Followers : {u.get('followers', 0)}"
                )
        else:
            results.append("── GitHub ──\n  No matching GitHub accounts found.")

        # ---- npm: package search (finds packages by or mentioning this person) ----
        # npm registry search is a free, unauthenticated JSON API
        npm_query = name.lower().replace(" ", "-")
        data = self._json_get(
            "https://registry.npmjs.org/-/v1/search",
            params={"text": npm_query, "size": 3}
        )
        if data and data.get("objects"):
            results.append("\n── npm Packages (matching name) ──")
            for obj in data["objects"][:3]:
                pkg = obj.get("package", {})
                results.append(
                    f"  Package   : {pkg.get('name', 'N/A')}\n"
                    f"  Version   : {pkg.get('version', 'N/A')}\n"
                    f"  Desc      : {pkg.get('description') or 'No description'}\n"
                    f"  Author    : {pkg.get('author', {}).get('name', 'N/A') if isinstance(pkg.get('author'), dict) else pkg.get('author', 'N/A')}\n"
                    f"  URL       : https://www.npmjs.com/package/{pkg.get('name', '')}"
                )

        return results

    # ==================================================================
    # 2. BUSINESS FILINGS
    #    APIs: SEC EDGAR full-text, SEC EDGAR company search, OpenCorporates
    # ==================================================================
    def _search_business(self, name: str) -> list:
        results = []

        # ---- SEC EDGAR: full-text search across all filings ----
        data = self._json_get(
            "https://efts.sec.gov/LATEST/search-index",
            params={
                "q": f'"{name}"',
                "forms": "10-K,S-1,DEF 14A,8-K,10-Q",
                "dateRange": "custom",
                "startdt": "2015-01-01",
                "enddt": "2026-02-01"
            },
            headers={**HEADERS, "User-Agent": "ResearchAgent contact@example.com"}
        )
        if data:
            hits = data.get("hits", {}).get("hits", [])
            if hits:
                results.append("── SEC EDGAR Filings ──")
                for hit in hits[:5]:
                    src = hit.get("_source", {})
                    names = src.get("display_names", ["N/A"])
                    results.append(
                        f"  Filing    : {src.get('form_type', 'N/A')}\n"
                        f"  Entity    : {names[0] if names else 'N/A'}\n"
                        f"  Filed     : {src.get('file_date', 'N/A')}\n"
                        f"  File Num  : {src.get('file_num', 'N/A')}"
                    )
            else:
                results.append("── SEC EDGAR ──\n  No filings found for this name.")
        else:
            results.append("── SEC EDGAR ──\n  Could not reach SEC EDGAR API.")

        # ---- SEC EDGAR: company name search ----
        data = self._json_get(
            "https://www.sec.gov/cgi-bin/browse-edgar",
            params={
                "company": name,
                "CIK": "",
                "type": "",
                "dateb": "",
                "owner": "include",
                "count": "10",
                "search_text": "",
                "action": "getcompany",
                "output": "atom"
            },
            headers={**HEADERS}
        )
        # The atom response is XML so we parse with regex
        if data is None:
            # Try the raw request and parse XML ourselves
            try:
                resp = requests.get(
                    "https://www.sec.gov/cgi-bin/browse-edgar",
                    params={
                        "company": name,
                        "CIK": "",
                        "type": "",
                        "owner": "include",
                        "count": "10",
                        "action": "getcompany",
                        "output": "atom"
                    },
                    headers={**HEADERS},
                    timeout=REQUEST_TIMEOUT
                )
                resp.raise_for_status()
                xml = resp.text

                # Pull company names and CIK numbers from atom entries
                entries = re.findall(
                    r'<title[^>]*>([^<]+)</title>.*?<cik>(\d+)</cik>',
                    xml,
                    re.DOTALL
                )
                if entries:
                    results.append("\n── SEC EDGAR Company Search ──")
                    for title, cik in entries[:5]:
                        results.append(
                            f"  Company   : {title.strip()}\n"
                            f"  CIK       : {cik}\n"
                            f"  Filings   : https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={cik}&type=&dateb=&owner=include&count=40"
                        )
            except Exception:
                pass

        # ---- OpenCorporates: free company registry API (no key needed for basic search) ----
        data = self._json_get(
            "https://api.opencorporates.com/v0.4/companies/search",
            params={"q": name, "per_page": 5}
        )
        if data and data.get("results", {}).get("companies"):
            results.append("\n── OpenCorporates Registry ──")
            for entry in data["results"]["companies"][:5]:
                co = entry.get("company", {})
                results.append(
                    f"  Company   : {co.get('name', 'N/A')}\n"
                    f"  Jurisdiction : {co.get('jurisdiction_code', 'N/A')}\n"
                    f"  Status    : {co.get('current_status') or 'Not listed'}\n"
                    f"  Incorporated : {co.get('incorporation_date') or 'Not listed'}\n"
                    f"  URL       : {co.get('opencorporates_url', 'N/A')}"
                )

        return results

    # ==================================================================
    # 3. COURTS
    #    APIs: CourtListener (PACER mirror, free JSON API by freelaw.org)
    # ==================================================================
    def _search_courts(self, name: str) -> list:
        results = []
        first, *rest = name.split()
        last = rest[0] if rest else first

        # ---- CourtListener: person/opinion search ----
        # Search for opinions mentioning this name
        data = self._json_get(
            "https://api.courtlistener.com/rest/v3/opinions/",
            params={
                "q": f'"{name}"',
                "ordering": "-date_filed",
                "limit": 5
            }
        )
        if data and data.get("results"):
            results.append("── CourtListener Opinions ──")
            for item in data["results"][:5]:
                case = item.get("case_name", "N/A")
                court = item.get("court", "N/A")
                filed = item.get("date_filed", "N/A")
                absolute_url = item.get("absolute_url", "")
                results.append(
                    f"  Case      : {case}\n"
                    f"  Court     : {court}\n"
                    f"  Filed     : {filed}\n"
                    f"  URL       : https://free.law{absolute_url}"
                )
        else:
            results.append("── CourtListener Opinions ──\n  No opinions found mentioning this name.")

        # ---- CourtListener: docket/case search ----
        data = self._json_get(
            "https://api.courtlistener.com/rest/v3/dockets/",
            params={
                "q": f'"{name}"',
                "ordering": "-date_filed",
                "limit": 5
            }
        )
        if data and data.get("results"):
            results.append("\n── CourtListener Dockets ──")
            for item in data["results"][:5]:
                results.append(
                    f"  Case      : {item.get('case_name', 'N/A')}\n"
                    f"  Court     : {item.get('court', 'N/A')}\n"
                    f"  Filed     : {item.get('date_filed', 'N/A')}\n"
                    f"  Docket #  : {item.get('docket_number', 'N/A')}\n"
                    f"  URL       : https://free.law{item.get('absolute_url', '')}"
                )

        # ---- CourtListener: judge/person search ----
        data = self._json_get(
            "https://api.courtlistener.com/rest/v3/judges/",
            params={
                "last_name": last,
                "first_name": first,
                "limit": 3
            }
        )
        if data and data.get("results"):
            results.append("\n── CourtListener Judges/Persons ──")
            for item in data["results"][:3]:
                results.append(
                    f"  Name      : {item.get('first_name', '')} {item.get('last_name', '')}\n"
                    f"  Born      : {item.get('birth_date') or 'N/A'}\n"
                    f"  Positions : {item.get('positions', 'N/A')}\n"
                    f"  URL       : https://free.law{item.get('absolute_url', '')}"
                )

        return results

    # ==================================================================
    # 4. LICENSES
    #    APIs: NPI Registry (healthcare), GitHub topics, PyPI author
    # ==================================================================
    def _search_licenses(self, name: str) -> list:
        results = []
        first, *rest = name.split()
        last = rest[0] if rest else ""

        # ---- NPI Registry: National Provider Index for healthcare professionals ----
        # Free, no API key, public JSON
        data = self._json_get(
            "https://api.npiregistry.cms.cms.gov/api/v2",
            params={
                "first_name": first,
                "last_name": last,
                "limit": 5
            }
        )
        if data and data.get("results"):
            results.append("── NPI Healthcare Registry ──")
            for item in data["results"][:5]:
                basic = item.get("basic", {})
                taxonomy = item.get("taxonomies", [{}])[0] if item.get("taxonomies") else {}
                addresses = item.get("addresses", [{}])
                addr = addresses[0] if addresses else {}
                results.append(
                    f"  Name        : {basic.get('first_name', '')} {basic.get('last_name', '')}\n"
                    f"  NPI         : {item.get('number', 'N/A')}\n"
                    f"  Credential  : {basic.get('credential', 'N/A')}\n"
                    f"  Specialty   : {taxonomy.get('display', 'N/A')}\n"
                    f"  Gender      : {basic.get('gender', 'N/A')}\n"
                    f"  City        : {addr.get('city', 'N/A')}\n"
                    f"  State       : {addr.get('state', 'N/A')}\n"
                    f"  Zip         : {addr.get('postal_code', 'N/A')}\n"
                    f"  Entity Type : {'Individual' if item.get('enumeration_type') == 'NPI-1' else 'Organization'}"
                )
        else:
            results.append("── NPI Healthcare Registry ──\n  No healthcare providers found with this name.")

        # ---- PyPI: search for Python packages authored by this person ----
        # PyPI JSON API is public, no key needed
        npm_query = name.lower().replace(" ", "-")
        data = self._json_get(f"https://pypi.org/pypi/{npm_query}/json")
        if data and data.get("info"):
            info = data["info"]
            results.append("\n── PyPI Package (exact name match) ──")
            results.append(
                f"  Package   : {info.get('name', 'N/A')}\n"
                f"  Author    : {info.get('author') or info.get('author_email', 'N/A')}\n"
                f"  Version   : {info.get('version', 'N/A')}\n"
                f"  Summary   : {info.get('summary') or 'No summary'}\n"
                f"  URL       : {info.get('home_page') or info.get('project_url', 'N/A')}"
            )

        # ---- GitHub: search by name in user bio ----
        data = self._json_get(
            "https://api.github.com/search/users",
            params={"q": f"{name} in:bio", "per_page": 3},
            headers={**HEADERS, "Accept": "application/vnd.github.v3+json"}
        )
        if data and data.get("items"):
            results.append("\n── GitHub Users (name in bio) ──")
            for u in data["items"][:3]:
                login = u.get("login", "")
                results.append(
                    f"  Username  : {login}\n"
                    f"  Profile   : https://github.com/{login}\n"
                    f"  Bio       : {u.get('bio') or 'No bio'}\n"
                    f"  Location  : {u.get('location') or 'Not listed'}"
                )

        return results

    # ==================================================================
    # 5. PROPERTY RECORDS
    #    APIs: US Census geocoding, OpenStreetMap Nominatim, GitHub location search
    # ==================================================================
    def _search_property(self, name: str) -> list:
        results = []

        # ---- GitHub: search users by location (uses the name as a location guess) ----
        # This finds people whose location field matches parts of the name,
        # useful if the name is also a city/town
        data = self._json_get(
            "https://api.github.com/search/users",
            params={"q": f"location:{name}", "per_page": 3},
            headers={**HEADERS, "Accept": "application/vnd.github.v3+json"}
        )
        if data and data.get("items"):
            results.append("── GitHub Users by Location ──")
            for u in data["items"][:3]:
                login = u.get("login", "")
                results.append(
                    f"  Username  : {login}\n"
                    f"  Profile   : https://github.com/{login}\n"
                    f"  Location  : {u.get('location') or 'N/A'}\n"
                    f"  Bio       : {u.get('bio') or 'No bio'}"
                )

        # ---- OpenStreetMap Nominatim: geocode the name as a place ----
        # Sometimes a person's name is also a place name
        data = self._json_get(
            "https://nominatim.openstreetmap.org/search",
            params={"q": name, "format": "json", "limit": 3},
            headers={**HEADERS, "User-Agent": "OSINTAgent research@example.com"}
        )
        if data and isinstance(data, list) and len(data) > 0:
            results.append("\n── OpenStreetMap Place Matches ──")
            for place in data[:3]:
                results.append(
                    f"  Place     : {place.get('display_name', 'N/A')}\n"
                    f"  Type      : {place.get('type', 'N/A')}\n"
                    f"  Lat/Lon   : {place.get('lat', 'N/A')}, {place.get('lon', 'N/A')}\n"
                    f"  OSM URL   : https://www.openstreetmap.org/?mlat={place.get('lat','0')}&mlon={place.get('lon','0')}&zoom=12"
                )
        else:
            results.append("\n── OpenStreetMap ──\n  No place matches found for this name.")

        # ---- US Census Bureau Geocoding API: check if name maps to an address ----
        # Public API, no key required
        try:
            resp = requests.get(
                "https://geocoding.census.gov/geocoder/locations/onelineaddress",
                params={
                    "address": name,
                    "benchmark": "Public_AR_Current",
                    "format": "json"
                },
                headers=HEADERS,
                timeout=REQUEST_TIMEOUT
            )
            resp.raise_for_status()
            data = resp.json()
            matches = data.get("result", {}).get("addressMatches", [])
            if matches:
                results.append("\n── Census Geocoder Matches ──")
                for m in matches[:3]:
                    coords = m.get("coordinates", {})
                    results.append(
                        f"  Address   : {m.get('matchedAddress', 'N/A')}\n"
                        f"  Lat/Lon   : {coords.get('lat', 'N/A')}, {coords.get('lon', 'N/A')}\n"
                        f"  FIPS      : {m.get('geographies', {}).get('Public Lands', [{}])[0].get('FIPS', 'N/A') if m.get('geographies') else 'N/A'}"
                    )
        except Exception:
            pass

        # ---- Summary: manual search links for property records ----
        results.append(
            "\n── Recommended Manual Property Searches ──\n"
            f"  These public databases require manual lookup for \"{name}\":\n"
            f"  • County Assessor   : Search your state/county assessor website by owner name\n"
            f"  • Zillow            : https://www.zillow.com (search by owner name)\n"
            f"  • PropertyShark     : https://www.propertyshark.com\n"
            f"  • PACER (court/lien): https://www.pacer.gov"
        )

        return results
