import os
from unittest                                                                import TestCase
from unittest.mock                                                           import patch
from mgraph_ai_service_mitmproxy.service.cache.schemas.Schema__Cache__Config import Schema__Cache__Config


class test_Schema__Cache__Config(TestCase):

    def test__init__(self):                                     # Test cache config initialization
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop('AKEIA_INJECT_NAMESPACE', None)
            with Schema__Cache__Config() as _:
                assert _.enabled == True
                assert _.base_url == "https://cache.dev.mgraph.ai"
                assert _.namespace == "wcf-results"
                assert _.timeout == 30
                assert _.strategy.value == "key_based"              # Verify KEY_BASED strategy
                assert _.data_file_id == "latest"
                assert _.cache_metadata == True
                assert _.track_stats == True

    def test__namespace__env_unset(self):
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop('AKEIA_INJECT_NAMESPACE', None)
            assert Schema__Cache__Config().namespace == "wcf-results"

    def test__namespace__env_set(self):
        with patch.dict(os.environ, {'AKEIA_INJECT_NAMESPACE': 'onboarding-staging'}):
            assert Schema__Cache__Config().namespace == "onboarding-staging"
