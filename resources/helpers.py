import random
import re
from faker import Faker
from faker.providers import BaseProvider
from resources.bankcodes import list_of_bankcodes
from resources.bics import list_of_bics

# --- Helpers ---
def random_int_from_interval(min_val, max_val):
    """Generate a random integer between min_val and max_val (inclusive)."""
    return random.randint(min_val, max_val)

def modulo(dividend: int, divisor: int) -> int:
    """Calculate the modulo of dividend by divisor."""
    return dividend % divisor

def punctuate(s: str, punctuation: bool = False) -> str:
    """
    Removes everything except letters (A–Z) by default.
    If punctuation=True, keeps '-', '.', and spaces.
    """
    if punctuation:
        return re.sub(r"[^a-zA-Z\-. ]", "", s)
    return re.sub(r"[^a-zA-Z]", "", s)

def fill(template: str, char: str, value: int, pad: str = "0") -> str:
    """Fill the template string by replacing occurrences of char with the digits of value, right-aligned and padded"""
    count = template.count(char)
    replacement = str(value).rjust(count, pad)
    result = []
    rep_index = 0
    for c in template:
        if c == char:
            result.append(replacement[rep_index])
            rep_index += 1
        else:
            result.append(c)
    return "".join(result)

# --- Faker Provider ---
class NumbersAtHand(BaseProvider):
    """
    Custom Faker provider for generating Belgian-style numbers (RRN, NSSO, IBAN, etc.)
    """

    list_of_bankcodes = list_of_bankcodes
    list_of_bics = list_of_bics

    def __init__(self, generator, punctuation: bool = True):
        super().__init__(generator)
        self.punctuation = punctuation

    # --- Generators ---

    def nsso_number(self, punctuation: bool | None = None) -> str:
        """Generate a Belgian NSSO number with optional punctuation."""
        punctuation = self.punctuation if punctuation is None else punctuation
        base = random_int_from_interval(1000, 1999999)
        control = 96 - (100 * base) % 97
        template = "bbbbbbb-cc"
        s = fill(punctuate(template, punctuation), "b", base)
        s = fill(s, "c", control)
        return s

    def company_number(self, punctuation: bool | None = None) -> str:
        """Generate a Belgian company number with optional punctuation."""
        punctuation = self.punctuation if punctuation is None else punctuation
        base = random_int_from_interval(2000000, 19999999)
        control = 97 - base % 97
        template = "bbbb.bbb.bcc"
        s = fill(punctuate(template, punctuation), "b", base)
        s = fill(s, "c", control)
        return s

    def ssin(
        self, year: int, month: int, day: int, punctuation: bool | None = None
    ) -> str:
        """Generate a Belgian Social Security Identification Number (SSIN) with optional punctuation."""
        punctuation = self.punctuation if punctuation is None else punctuation
        counter = random_int_from_interval(1, 999)
        base = ((year % 100) * 10_000_000) + (month * 100_000) + (day * 1000) + counter
        checksum = (
            (97 - ((base + 2_000_000_000) % 97)) if year >= 2000 else (97 - base % 97)
        )
        template = "yy.mm.dd-nnn.cc"
        s = fill(punctuate(template, punctuation), "y", year % 100)
        s = fill(s, "m", month)
        s = fill(s, "d", day)
        s = fill(s, "n", counter)
        s = fill(s, "c", checksum)
        return s

    def iban_number(self, punctuation: bool | None = None) -> str:
        """Generate a Belgian IBAN number with optional punctuation."""
        punctuation = self.punctuation if punctuation is None else punctuation
        country = "BE"

        bankcode = self.random_bankcode()
        account_nbr = random_int_from_interval(0, 9_999_999)

        # National check: (bankcode*10^7 + account_nbr) % 97  (97 if 0)
        base = int(bankcode) * 10**7 + account_nbr
        national_check = base % 97
        if national_check == 0:
            national_check = 97

        # BBAN (12 digits)
        bban = f"{int(bankcode):03d}{account_nbr:07d}{national_check:02d}"

        # IBAN checksum: move "BE00" to the end, convert letters to numbers
        rearranged = bban + "BE00"
        numeric = "".join(
            str(ord(ch) - 55) if ch.isalpha() else ch for ch in rearranged
        )
        remainder = int(numeric) % 97
        checksum = 98 - remainder

        # Fill template
        template = "oocc bbba aaaa aann"
        s = fill(punctuate(template, punctuation), "o", country)
        s = fill(s, "c", f"{checksum:02d}")
        s = fill(s, "b", bankcode)
        s = fill(s, "a", f"{account_nbr:07d}")
        s = fill(s, "n", f"{national_check:02d}")
        return s

    def bic_code(self) -> str:
        """Generate a random BIC code from the list of valid BICs."""
        return random.choice(self.list_of_bics)

    def random_bankcode(self) -> int:
        """Generate a random bank code from the list of valid bank codes."""
        return random.choice(self.list_of_bankcodes)

    def establishment_unit_number(self, punctuation: bool | None = None) -> str:
        """Generate a Belgian establishment unit number with optional punctuation."""
        punctuation = self.punctuation if punctuation is None else punctuation
        base = random_int_from_interval(20_000_000, 29_999_999)
        checksum = 97 - base % 97
        template = "b.bbb.bbb.bcc"
        s = fill(punctuate(template, punctuation), "b", base)
        s = fill(s, "c", checksum)
        return s


fake = Faker("nl_BE")
numbers = NumbersAtHand(fake, punctuation=False)
fake.add_provider(numbers)
