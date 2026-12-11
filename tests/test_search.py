import app as mandarin_app


def words_for(query):
    return [entry["word"] for entry in mandarin_app.search_entries(query)]


def test_exact_english_match_returns_only_exact_word():
    assert words_for("when") == ["什么时候"]


def test_english_meaning_alias_returns_only_the_exact_entry():
    assert words_for("pass") == ["通过"]
    assert words_for("through") == ["通过"]
    assert words_for("to pass") == ["通过"]


def test_exact_chinese_match_returns_only_exact_word():
    assert words_for("洗手间") == ["洗手间"]


def test_exact_traditional_chinese_match_returns_simplified_entry():
    assert words_for("洗手間") == ["洗手间"]


def test_not_enough_is_searchable_in_both_scripts_and_english():
    for query in ("不够", "不夠", "bu gou", "bù gòu", "not enough", "insufficient"):
        assert words_for(query) == ["不够"]


def test_exact_pinyin_match_returns_only_exact_word():
    assert words_for("zuo bian") == ["左边"]


def test_fire_and_asia_have_exact_dictionary_matches():
    for query in ("火", "huǒ", "huo", "fire"):
        assert words_for(query) == ["火"]

    for query in ("亚洲", "亞洲", "yǎ zhōu", "ya zhou", "Asia"):
        assert words_for(query) == ["亚洲"]


def test_new_daily_use_word_returns_a_dictionary_entry():
    result = mandarin_app.search_entries("產品")

    assert [entry["word"] for entry in result] == ["产品"]
    assert result[0]["english"] == "product"


def test_taiwan_term_and_mainland_alias_find_the_same_spoon_entry():
    for query in ("汤匙", "湯匙", "tang chi", "tāng chí", "勺子", "shao zi", "sháo zi", "spoon"):
        assert words_for(query) == ["汤匙"]


def test_taiwan_contact_term_and_legacy_form_find_the_same_entry():
    assert words_for("联系") == ["联络"]
    assert words_for("聯絡") == ["联络"]
    assert words_for("聯繫") == ["联络"]


def test_mainland_terms_find_taiwan_primary_entries():
    expected_aliases = {
        "早上好": "早安",
        "饭店": "餐厅",
        "地铁": "捷运",
        "出租车": "计程车",
        "服务员": "服务生",
        "项目": "专案",
        "视频": "影片",
        "网络": "网路",
        "空调": "冷气",
        "摩托车": "机车",
        "午饭": "午餐",
        "晚饭": "晚餐",
        "外卖": "外送",
        "工资": "薪水",
        "登录": "登入",
        "尺码": "尺寸",
        "质量": "品质",
        "登机牌": "登机证",
        "航班": "班机",
        "简历": "履历",
        "培训": "训练",
    }

    for mainland_term, taiwan_term in expected_aliases.items():
        assert words_for(mainland_term) == [taiwan_term]


def test_taiwan_bus_term_and_mainland_aliases_find_the_same_entry():
    for query in ("公车", "公車", "gong che", "gōng chē", "公交车", "公交車", "gong jiao che", "bus"):
        assert words_for(query) == ["公车"]


def test_partial_search_still_works():
    assert words_for("cof")[0] == "咖啡"


def test_punctuation_only_query_returns_no_results():
    assert words_for("!!!") == []


def test_example_audio_text_omits_quote_marks():
    result = mandarin_app.search_entries("nǐ hǎo")[0]
    speech_texts = [example["speech_text"] for example in result["examples"]]

    assert "老师说：你好，同学们。" in speech_texts
    assert all("'" not in text and '"' not in text for text in speech_texts)
