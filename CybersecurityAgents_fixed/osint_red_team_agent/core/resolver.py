class EntityResolver:
    def resolve(self, findings):
        seen = {}
        for f in findings:
            key = (f.get("type"), f.get("name"))
            if key not in seen:
                seen[key] = f
            else:
                seen[key]["confidence"] = min(
                    1.0, seen[key]["confidence"] + 0.1
                )
        return list(seen.values())
