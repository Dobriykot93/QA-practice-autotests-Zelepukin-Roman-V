
VALID_SYMBOLS  = [
    "TEST_name-with_undersco25",    #25 символов, тире, английский, подчеркивание, цифры, верхний регистр, нижний регистр
    "TEST-name_with_undersc24",     #24 символов, тире, английский, подчеркивание, верхний регистр, нижний регистр
    "TEST_name-113",     #13 символов, тире, английский, подчеркивание, верхний регистр, нижний регистр
    "A_5",              #3 символа, цифра и спец символ подчеркивание
    "A6",               #2 символа, цифра и верхний регистр
    "a-5",              #3 символа, цифра и спец символ тире, нижний регистр
    "a6"                #2 символа, цифра и нижний регистр
     ]

INVALID_SYMBOLS = [
    ("a","Please enter 2 or more characters"),
    ("TEST_name-with_undersco126" ,"Please enter no more than 25 characters"),
    ("TEST_name№№","Enter a valid string consisting of letters, numbers, underscores or hyphens.")]

VALID_EMAILS = [
    "test@romanRZV.com",
    "roman.RZV+tag@example.com",
    "roman_RZV@example.ru",
    "roman-RZV@example.ru",
    "roman@localhost",
    "a@b.co",
]

INVALID_EMAILS = [
    ("romantest", "Enter a valid email address."),
    ("@example.com", "Enter a valid email address."),
    ("roman@", "Enter a valid email address."),
    ("roman@example", "Enter a valid email address."),
    ("roman@@example.com", "Enter a valid email address."),
    ("roman example@example.com", "Enter a valid email address."),
    ("roman@.com", "Enter a valid email address."),
    ("roman@example..com", "Enter a valid email address.")
    ]

VALID_PASSWORDS = [
    "Azrvef1!",          # ровно 8 символов (минимум), все 5 условий
    "StzrvPass1@",      # обычный валидный
    "A1!aazrv",          # 8 символов, разные регистры/цифра/символ
    "Zz9!Zz9!",          # повторяющиеся пары
    "Qwerty12#",         # буквы + цифры + символ
    "LongPassword123$",  # длинный валидный
    "aB3$efgh",          # нижний/верхний/цифра/символ, 8 символов
]

INVALID_PASSWORDS = [
    ("ZRVdef1", "Low password complexity"),       # 7 символов — меньше минимума
    ("zrvdef1!", "Low password complexity"),      # нет заглавной
    ("ABCZRV1!", "Low password complexity"),      # нет строчной
    ("Abzrvfg!", "Low password complexity"),      # нет цифры
    ("Azrvef12", "Low password complexity"),      # нет особого символа
]
NAME_CHECKBOXES = [
    "One",
    "Two",
    "Three",
]

MULTI_CHECKBOX_CASES = [
    (["One", "Two"]),
    (["Two", "Three"]),
    (["One", "Three"]),
    (["One", "Two", "Three"]),
]