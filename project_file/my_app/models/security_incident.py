class SecurityIncident:
    def __init__(self, title, severity, status, date):
        self.title = title
        self.severity = severity
        self.status = status
        self.date = date

    def is_critical(self):
        return self.severity.lower() == "critical"

    def close_incident(self):
        self.status = "closed"

    def to_tuple(self):
        return (self.title, self.severity, self.status, self.date)

    def __str__(self):
        return f"Incident({self.title}, {self.severity}, {self.status})"
