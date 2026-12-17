import logging
import unittest

from request_id_logging import (
    RequestIdFilter,
    RequestIdFormatter,
    clear_request_id,
    get_request_id,
    install,
    new_request_id,
    set_request_id,
)


class RequestIdTests(unittest.TestCase):
    def setUp(self):
        clear_request_id()

    def tearDown(self):
        clear_request_id()

    def test_new_request_id_is_unique(self):
        self.assertNotEqual(new_request_id(), new_request_id())

    def test_set_and_get(self):
        self.assertEqual(set_request_id("abc"), "abc")
        self.assertEqual(get_request_id(), "abc")

    def test_generated_when_missing(self):
        rid = set_request_id()
        self.assertTrue(rid)
        self.assertEqual(get_request_id(), rid)

    def test_clear(self):
        set_request_id("abc")
        clear_request_id()
        self.assertIsNone(get_request_id())

    def test_filter_adds_the_field(self):
        set_request_id("rid-1")
        record = logging.LogRecord("t", logging.INFO, "f", 1, "msg", None, None)
        self.assertTrue(RequestIdFilter().filter(record))
        self.assertEqual(record.request_id, "rid-1")

    def test_filter_uses_a_default_when_unset(self):
        record = logging.LogRecord("t", logging.INFO, "f", 1, "msg", None, None)
        RequestIdFilter(default="none").filter(record)
        self.assertEqual(record.request_id, "none")

    def test_custom_field_name(self):
        set_request_id("rid-2")
        record = logging.LogRecord("t", logging.INFO, "f", 1, "msg", None, None)
        RequestIdFilter(field="trace").filter(record)
        self.assertEqual(record.trace, "rid-2")

    def test_formatter_adds_the_field(self):
        set_request_id("rid-3")
        record = logging.LogRecord("t", logging.INFO, "f", 1, "msg", None, None)
        out = RequestIdFormatter("%(request_id)s %(message)s").format(record)
        self.assertEqual(out, "rid-3 msg")

    def test_install_attaches_a_filter(self):
        logger = logging.getLogger("request-id-tests")
        install(logger)
        self.assertTrue(any(isinstance(f, RequestIdFilter) for f in logger.filters))


if __name__ == "__main__":
    unittest.main()
