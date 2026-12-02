import os
import unittest
from unittest.mock import patch

from app import enabled_features


class FeatureFlagTests(unittest.TestCase):
    def test_beta_is_hidden_by_default(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(enabled_features(), ["profile"])

    def test_beta_can_be_enabled(self):
        with patch.dict(os.environ, {"ENABLE_BETA": "1"}):
            self.assertEqual(enabled_features(), ["profile", "beta-label"])
