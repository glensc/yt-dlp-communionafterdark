# ⚠ Don't use relative imports
from yt_dlp.extractor.common import InfoExtractor


class CommunionAfterDarkIE(InfoExtractor):
    IE_NAME = 'communionafterdark'
    IE_DESC = 'Communion After Dark'
    _VALID_URL = r'https?://(?:www\.)?communionafterdark\.com/(?P<id>[^/?#]+)'

    def _real_extract(self, url):
        ...
