from faker import Faker

faker = Faker("en_IN")

GENERATORS = {
    "pg-name": lambda: f"{faker.last_name()} PG {faker.bothify('??##').upper()}",
    "address": lambda: faker.address().replace("\n", ", "),
    "rent": lambda: f"{faker.random_int(5000, 20000, step = 500)}",
    "small-integer": lambda: f"{faker.random_int(1,20)}"
}

def generate(kind: str) -> str:
    try:
        return GENERATORS[kind.lower()]()
    except KeyError:
        raise ValueError(
            f"No generator for '{kind}'."
        )
