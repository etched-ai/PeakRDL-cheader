
C_KEYWORDS = {
    # Base
    "auto", "break", "case", "char", "const", "continue", "default", "do",
    "double", "else", "enum", "extern", "float", "for", "goto", "if", "int",
    "long", "register", "return", "short", "signed", "sizeof", "static",
    "struct", "switch", "typedef", "union", "unsigned", "void", "volatile",
    "while",

    # C99
    "inline", "restrict",

    # C23
    "alignas", "alignof", "bool", "constexpr", "false", "nullptr",
    "static_assert", "thread_local", "true", "typeof", "typeof_unqual",

    # Underscore-prefixed spellings. These are the actual keywords in C99/C11 --
    # the unprefixed forms above are macros in <stdbool.h>/<stdalign.h>/
    # <stdnoreturn.h>/<threads.h> that expand to them, and only became keywords
    # proper in C23. A field literally named "_Bool" or "_Atomic" was previously
    # emitted verbatim and produced a header that does not compile under any C
    # standard.
    "_Alignas", "_Alignof", "_Atomic", "_BitInt", "_Bool", "_Complex",
    "_Decimal128", "_Decimal32", "_Decimal64", "_Generic", "_Imaginary",
    "_Noreturn", "_Static_assert", "_Thread_local",
}

# Generated headers are routinely included from C++ translation units (and this
# generator's sibling exporters emit .cc files directly), where a struct member
# named e.g. "class", "new", "operator", "template" or "private" is a hard syntax
# error. The C keyword list alone does not cover those, so they are filtered too.
# Filtering a superset is safe: the only effect is an underscore suffix on an
# identifier that would otherwise have been legal in C.
CPP_KEYWORDS = {
    "and", "and_eq", "asm", "bitand", "bitor", "catch", "char16_t", "char32_t",
    "char8_t", "class", "co_await", "co_return", "co_yield", "compl", "concept",
    "const_cast", "consteval", "constinit", "decltype", "delete", "dynamic_cast",
    "explicit", "export", "friend", "mutable", "namespace", "new", "noexcept",
    "not", "not_eq", "operator", "or", "or_eq", "private", "protected", "public",
    "reflexpr", "reinterpret_cast", "requires", "static_cast", "template",
    "this", "throw", "try", "typeid", "typename", "using", "virtual", "wchar_t",
    "xor", "xor_eq",
}

RESERVED_IDENTIFIERS = C_KEYWORDS | CPP_KEYWORDS


def kw_filter(s: str) -> str:
    """
    Make all user identifiers 'safe' and ensure they do not collide with
    C or C++ keywords.

    If a reserved word is encountered, add an underscore suffix.
    """
    if s in RESERVED_IDENTIFIERS:
        s += "_"
    return s
