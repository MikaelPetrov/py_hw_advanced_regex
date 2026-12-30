import csv
import re

PHONE_PATTERN = re.compile(
    r"(?:\+7|8)?[\s(]*(\d{3})[)\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})"
    r"(?:[\s(]*(?:доб\.?|добавочный)\s*(\d+)\)?)?"
)


def fix_phone(match):
    a, b, c, d, ext = match.groups()
    return f"+7({a}){b}-{c}-{d} доб.{ext}" if ext else f"+7({a}){b}-{c}-{d}"


def main():
    with open("phonebook_raw.csv", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)

        merged_by_key = {}
        for row in reader:
            if not row or not any(row):
                continue

            fio = " ".join(row[:3]).split()
            if len(fio) < 3:
                fio += [""] * (3 - len(fio))
            row[:3] = fio[:3]

            if len(row) > 5 and row[5]:
                row[5] = PHONE_PATTERN.sub(fix_phone, row[5])

            key = (row[0], row[1])
            merged = merged_by_key.get(key)
            if merged is None:
                merged_by_key[key] = row
            else:
                for i, value in enumerate(row):
                    if value and not merged[i]:
                        merged[i] = value

    with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(merged_by_key.values())


if __name__ == "__main__":
    main()
