import lists as ex04


def test_list_of_phones_basic():
    assert ex04.list_of_phones("Google Pixel,Samsung Galaxy") == [
        "Google Pixel",
        "Samsung Galaxy",
    ]


def test_list_of_phones_empty():
    assert ex04.list_of_phones("") == []


def test_list_of_phones_trailing_commas():
    assert ex04.list_of_phones("Google Pixel,") == ["Google Pixel"]


def test_list_of_phones_spaces():
    assert ex04.list_of_phones(" Google Pixel , Samsung Galaxy ") == [
        " Google Pixel ",
        " Samsung Galaxy ",
    ]


def test_phone_brands_basic():
    assert ex04.phone_brands("Google Pixel,Samsung Galaxy") == ["Google", "Samsung"]


def test_phone_brands_duplicates():
    assert ex04.phone_brands("Google Pixel,Google Pixel 2") == ["Google"]


def test_phone_brands_empty():
    assert ex04.phone_brands("") == []


def test_phone_models_basic():
    assert ex04.phone_models("Google Pixel,Samsung Galaxy S23") == [
        "Pixel",
        "Galaxy S23",
    ]


def test_phone_models_duplicates():
    assert ex04.phone_models("Google Pixel,Google Pixel 2,Google Pixel") == [
        "Pixel",
        "Pixel 2",
    ]


def test_phone_models_empty():
    assert ex04.phone_models("") == []


def test_phone_models_no_model():
    assert ex04.phone_models("Nokia") == []


def test_model_and_brand_tuple_basic():
    assert ex04.model_and_brand_tuple("Google Pixel,Samsung Galaxy S23") == (
        ("Google", "Samsung"),
        ("Pixel", "Galaxy S23"),
    )


def test_model_and_brand_tuple_duplicates():
    assert ex04.model_and_brand_tuple("Google Pixel,Google Pixel") == (
        ("Google",),
        ("Pixel",),
    )


def test_model_and_brand_tuple_no_model():
    assert ex04.model_and_brand_tuple("Nokia") == (("Nokia",), ())


def test_model_and_brand_tuple_empty():
    assert ex04.model_and_brand_tuple("") == ((), ())


def test_search_by_brand_basic():
    phones = "Google Pixel,Samsung Galaxy"
    assert ex04.search_by_brand(phones, "Google") == ["Google Pixel"]


def test_search_by_brand_multiple_matches():
    phones = "Google Pixel,Google Pixel 2,Samsung Galaxy"
    assert ex04.search_by_brand(phones, "Google") == ["Google Pixel", "Google Pixel 2"]


def test_search_by_brand_case_insensitive():
    phones = "Google Pixel,google Pixel 2"
    assert ex04.search_by_brand(phones, "google") == ["Google Pixel", "google Pixel 2"]


def test_search_by_brand_no_match():
    phones = "Google Pixel,Samsung Galaxy"
    assert ex04.search_by_brand(phones, "HTC") == []


def test_search_by_model_basic():
    phones = "Google Pixel,Samsung Galaxy S23"
    assert ex04.search_by_model(phones, "Pixel") == ["Google Pixel"]


def test_search_by_model_multiple_matches():
    phones = "Google Pixel,Google Pixel 2,Samsung Galaxy S23"
    assert ex04.search_by_model(phones, "Pixel") == ["Google Pixel", "Google Pixel 2"]


def test_search_by_model_case_insensitive():
    phones = "Google Pixel,google pixel 2"
    assert ex04.search_by_model(phones, "pixel") == ["Google Pixel", "google pixel 2"]


def test_search_by_model_no_match():
    phones = "Google Pixel,Samsung Galaxy"
    assert ex04.search_by_model(phones, "Magic5") == []
