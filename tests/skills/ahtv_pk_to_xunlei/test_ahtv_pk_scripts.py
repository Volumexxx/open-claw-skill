from __future__ import annotations

import sys
import unittest
from datetime import date
from pathlib import Path


SCRIPTS_DIR = Path(__file__).resolve().parents[3] / "skills" / "ahtv-pk-to-xunlei" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from ahtv_pk_lib import (  # noqa: E402
    build_target_filename,
    extract_video_url,
    parse_column_page,
    parse_date_expression,
    parse_search_results,
)


class ParseDateExpressionTests(unittest.TestCase):
    def test_single_date_defaults_to_2026(self) -> None:
        result = parse_date_expression("3月5日", latest_date=date(2026, 3, 26))
        self.assertEqual(result.mode, "single")
        self.assertEqual(result.normalized_dates, ["2026-03-05"])
        self.assertEqual(result.errors, [])

    def test_list_shorthand_inherits_month(self) -> None:
        result = parse_date_expression("3月5、6、7、8日", latest_date=date(2026, 3, 26))
        self.assertEqual(
            result.normalized_dates,
            ["2026-03-05", "2026-03-06", "2026-03-07", "2026-03-08"],
        )

    def test_closed_range_expands_inclusively(self) -> None:
        result = parse_date_expression("3月5-10日", latest_date=date(2026, 3, 26))
        self.assertEqual(result.mode, "range")
        self.assertEqual(result.normalized_dates[0], "2026-03-05")
        self.assertEqual(result.normalized_dates[-1], "2026-03-10")
        self.assertEqual(len(result.normalized_dates), 6)

    def test_open_range_excludes_start_day(self) -> None:
        result = parse_date_expression("3月5日之后", latest_date=date(2026, 3, 10))
        self.assertEqual(result.mode, "open_range")
        self.assertEqual(
            result.normalized_dates,
            ["2026-03-06", "2026-03-07", "2026-03-08", "2026-03-09", "2026-03-10"],
        )

    def test_multiple_segments_are_deduped_and_sorted(self) -> None:
        result = parse_date_expression("3月5日,3月5-7日", latest_date=date(2026, 3, 26))
        self.assertEqual(result.mode, "list")
        self.assertEqual(
            result.normalized_dates,
            ["2026-03-05", "2026-03-06", "2026-03-07"],
        )


class HtmlParsingTests(unittest.TestCase):
    def test_parse_search_results_prefers_episode_links(self) -> None:
        html_text = """
        <ul id="searchListData">
          <li>
            <a href="https://www.ahtv.cn/pindao/ahzh/pk/split/2026-03-26/FzeOqNSzCh5sXhEo.html"
               title="快乐无敌大PK整期-2026-03-25">快乐无敌大PK整期-2026-03-25</a>
            <span class="publish-time">2026-03-26</span>
          </li>
          <li>
            <a href="https://www.ahtv.cn/newindex/folder9162/2026-03-24/mMblgT2DUhiVepAx.html"
               title="其他内容">其他内容</a>
            <span class="publish-time">2026-03-24</span>
          </li>
        </ul>
        <a href="https://www.ahtv.cn/search/?search_text=%E5%BF%AB%E4%B9%90&page=4">4</a>
        """
        items, max_page = parse_search_results(html_text)
        self.assertEqual(max_page, 4)
        self.assertEqual(len(items), 1)
        self.assertTrue(items[0].is_full_episode)
        self.assertEqual(items[0].air_date, "2026-03-25")

    def test_parse_column_page_filters_to_pk_split_links(self) -> None:
        html_text = """
        <div>
          <a href="https://www.ahtv.cn/pindao/ahzh/pk/split/2026-03-12/h1CTIyW9N8HAYvkN.html"
             title="快乐无敌大PK整期-2026-03-11">快乐无敌大PK整期-2026-03-11</a>
          <a href="https://www.ahtv.cn/pindao/ahzh/jyhds"
             title="家有好大事">家有好大事</a>
        </div>
        <a href="https://www.ahtv.cn/pindao/ahzh/pk/index_79.html">最后一页</a>
        """
        items, max_page = parse_column_page(html_text)
        self.assertEqual(max_page, 79)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].air_date, "2026-03-11")

    def test_extract_video_url_from_hidden_input(self) -> None:
        html_text = """
        <input type="hidden" name="m3u8" id="m3u8"
               value="https://vod.ahtv.cn/video/2026/03/26/ae823f53f47d3ee152cd41c4483526cc.mp4" />
        """
        self.assertEqual(
            extract_video_url(html_text),
            "https://vod.ahtv.cn/video/2026/03/26/ae823f53f47d3ee152cd41c4483526cc.mp4",
        )

    def test_target_filename_is_stable(self) -> None:
        self.assertEqual(
            build_target_filename("2026-03-15"),
            "快乐无敌大PK.2026.S02E0315.mp4",
        )


if __name__ == "__main__":
    unittest.main()
