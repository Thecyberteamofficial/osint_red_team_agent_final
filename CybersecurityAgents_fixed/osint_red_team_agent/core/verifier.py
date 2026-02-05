class Verifier:
    def verify(self, findings):
        verified = []
        for f in findings:
            if f["confidence"] >= 0.6:
                verified.append(f)
        return verified
