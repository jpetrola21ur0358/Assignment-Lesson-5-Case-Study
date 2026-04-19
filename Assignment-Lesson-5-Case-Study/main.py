data = [
    {
        "region": "Region I",
        "Kindergarten": 100000,
        "ES": 500000,
        "JHS": 300000,
        "SHS": 150000,
        "ALS": 20000,
        "Sub-Total": 1070000
    },
    {
        "region": "Region II",
        "Kindergarten": 120000,
        "ES": 450000,
        "JHS": 280000,
        "SHS": 130000,
        "ALS": 15000,
        "Sub-Total": 995000
    },
    {
        "region": "Region III",
        "Kindergarten": 140000,
        "ES": 600000,
        "JHS": 350000,
        "SHS": 200000,
        "ALS": 25000,
        "Sub-Total": 1315000
    },
    {
        "region": "Region IV-A",
        "Kindergarten": 318701,
        "ES": 1803659,
        "JHS": 1251061,
        "SHS": 525656,
        "ALS": 35294,
        "Sub-Total": 3934371
    },
    {
        "region": "Region V",
        "Kindergarten": 139983,
        "ES": 839048,
        "JHS": 578409,
        "SHS": 261778,
        "ALS": 39851,
        "Sub-Total": 1859069
    }
]

class EnrollmentProcessor:
    def __init__(self, dataset):
        self.dataset = dataset

    def process(self):
        pass

# Task 2.1
class TotalEnrollmentProcessor(EnrollmentProcessor):
    def process(self):
        result = {}
        for d in self.dataset:
            result[d["region"]] = d["Sub-Total"]
        return result


class LevelEnrollmentProcessor(EnrollmentProcessor):
    def __init__(self, dataset, level):
        super().__init__(dataset)
        self.level = level

    def process(self):
        result = {}
        for d in self.dataset:
            result[d["region"]] = d[self.level]
        return result

# Task 2.3
class RegionEnrollmentProcessor(EnrollmentProcessor):
    def __init__(self, dataset, region):
        super().__init__(dataset)
        self.region = region

    def process(self):
        for d in self.dataset:
            if d["region"] == self.region:
                return d
        return None

class TopRegionsProcessor(EnrollmentProcessor):
    def process(self):
        sorted_data = sorted(self.dataset, key=lambda x: x["SHS"], reverse=True)
        return sorted_data[:3]

VALID_LEVELS = ["Kindergarten", "ES", "JHS", "SHS", "ALS"]
VALID_REGIONS = [d["region"] for d in data]

def get_valid_level():
    while True:
        level = input("Enter level: ")
        if level in VALID_LEVELS:
            return level
        else:
            print("Invalid level. Try again.")

def get_valid_region(prompt="Enter region: "):
    while True:
        region = input(prompt)
        if region in VALID_REGIONS:
            return region
        else:
            print("Invalid region. Try again.")

def menu():
    while True:
        print("\nMENU")
        print("1. Total enrollment per region")
        print("2. Enrollment by level")
        print("3. Enrollment comparison (2 regions)")
        print("4. Top 3 regions (SHS)")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            processor = TotalEnrollmentProcessor(data)
            result = processor.process()
            for region, total in result.items():
                print(f"{region} - {total:,}")

        elif choice == "2":
            level = get_valid_level()
            processor = LevelEnrollmentProcessor(data, level)
            result = processor.process()

            print(f"\nLevel: {level}")
            for region, value in result.items():
                print(f"{region} - {value:,}")

        elif choice == "3":
            region1 = get_valid_region("Enter first region: ")
            region2 = get_valid_region("Enter second region: ")

            proc1 = RegionEnrollmentProcessor(data, region1)
            proc2 = RegionEnrollmentProcessor(data, region2)

            r1 = proc1.process()
            r2 = proc2.process()

            print("\nLevel\t\t", region1, "\t\t%\t", region2, "\t\t%")

            for level in VALID_LEVELS:
                total_level = sum(d[level] for d in data)

                val1 = r1[level]
                val2 = r2[level]

                pct1 = (val1 / total_level) * 100
                pct2 = (val2 / total_level) * 100

                print(f"{level}\t{val1:,}\t{pct1:.2f}%\t{val2:,}\t{pct2:.2f}%")

        elif choice == "4":
            processor = TopRegionsProcessor(data)
            result = processor.process()

            print("\nTop 3 Regions (SHS):")
            for d in result:
                print(f"{d['region']} - {d['SHS']:,}")

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")
menu()