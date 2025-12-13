class ITTicket:
    def __init__(self, issue, priority, status, date_reported):
        self.issue = issue
        self.priority = priority
        self.status = status
        self.date_reported = date_reported

    def mark_resolved(self):
        self.status = "closed"

    def is_high_priority(self):
        return self.priority.lower() == "high"

    def to_tuple(self):
        return (self.issue, self.priority, self.status, self.date_reported)

    def __str__(self):
        return f"ITTicket({self.issue}, {self.priority}, {self.status})"
