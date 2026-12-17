from dataclasses import dataclass

@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int

    @classmethod
    def parse(cls, text):
        major, minor, patch = text.split(".")
        return cls(int(major), int(minor), int(patch))

    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"


versions = [
    Version.parse("1.10.0"),
    Version.parse("1.9.2"),
    Version.parse("1.9.10"),
    Version.parse("2.0.0")
]

print([str(v) for v in sorted(versions)])
print(max(versions))
print(Version.parse("1.10.0") == Version(1, 10, 0))