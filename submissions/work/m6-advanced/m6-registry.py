class Exporter:
    registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Exporter.registry[cls.fmt] = cls

    @classmethod
    def create(cls, fmt):
        return cls.registry[fmt]()


class CsvExporter(Exporter):
    fmt = "csv"

    def export(self, data):
        return "\n".join(
            ",".join(str(value) for value in row)
            for row in data
        )


class JsonExporter(Exporter):
    fmt = "json"

    def export(self, data):
        return data


data = [[1, "Asha"], [2, "Ravi"]]

print(list(Exporter.registry.keys()))

csv = Exporter.create("csv")
print(csv.export(data))

json = Exporter.create("json")
print(json.export(data))
