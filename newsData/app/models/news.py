from datetime import datetime

class NewsModel:
    def __init__(self, title, url, source):
        self.title = title
        self.url = url
        self.source = source
        self.published_at = datetime.utcnow()
