class FormatDateService():
    def format_date(date):
        return date.strftime('%Y-%m-%d %H:%M:%S') if date else None
