from analysis import calculate_average_price, find_most_expensive_property, find_cheapest_property, find_properties_per_location, calculate_average_price_per_location, filter_properties_by_minimum_price
import unittest

class TestAnalysisFunctions(unittest.TestCase):
    properties = [
        {"id": "P001", "price": 1_200_000, "bedrooms": 2, "location": "Sandton"}, 
        {"id": "P002", "price": 850_000, "bedrooms": 1, "location": "Randburg"},
        {"id": "P003", "price": 2_500_000, "bedrooms": 4, "location": "Sandton"},
        {"id": "P004", "price": 950_000, "bedrooms": 2, "location": "Randburg"},
        {"id": "P005", "price": 1_700_000, "bedrooms": 3, "location": "Sandton"}
    ]

    invalid_data_samples = [
        [
            {"id": "P001", "p": 1_200_000, "bedrooms": 2, "location": "Sandton"}, 
            {"id": "P002", "price": 850_000, "bedrooms": 1, "l": "Randburg"},
            {"id": "P003", "price": 2_500_000, "bedrooms": 4},
            {"dd": "P004", "price": 950_000, "bedrooms": 2, "location": "Randburg"},
            {"price": 1_700_000, "bedrooms": 3, "location": "Sandton"},
        ],
        [
            {"price": 1_200_000, "bedrooms": 2}, 
            {"id": "P002", "price": 850_000, "bedrooms": 1},
            {"location": "Sandton"},
            {"price": 950_000, "bedrooms": 2},
            {"location": "Sandton"},
        ],
        [
            {"price": 1_200_000, "bedrooms": 2}, 
            {"bedrooms": 1},
            {"price": 2_500_000},
            {"bedrooms": 2},
            {"location": "Sandton"},
        ]
    ]

    def test_calculate_average_price(self):
        correct_avg_price = 1440000
        prices = [property["price"] for property in self.properties]
        avg_price = calculate_average_price(prices)
        self.assertEqual(avg_price, correct_avg_price, f"Average price should be {correct_avg_price}.")

    def test_calculate_average_price_with_empty_list(self):
        avg_price = calculate_average_price([])
        self.assertEqual(avg_price, None, f"Average price should be zero.")

    def test_calculate_average_price_raises_type_error_with_invalid_data(self):
        invalid_inputs = [
            ["50000"],
            [False],
        ]
        for idx, invalid_prices in enumerate(invalid_inputs):
            with self.subTest(f"Invalid data sample {idx+1}", i=idx):
                with self.assertRaises(TypeError) as context:
                    calculate_average_price(invalid_prices)

                self.assertIn("Items must be integer values. Item with index", str(context.exception))
                self.assertIn(type(invalid_prices[0]).__name__, str(context.exception))

    def test_find_most_expensive_property(self):
        most_expensive_property = find_most_expensive_property(self.properties)
        self.assertEqual(most_expensive_property["id"], "P003", "Should match most expensive property ID number.")

    def test_find_most_expensive_property_with_empty_list(self):
        most_expensive_property = find_most_expensive_property([])
        self.assertEqual(most_expensive_property, {}, "Should find no property.")

    def test_find_most_expensive_property_raises_key_error_with_invalid_data(self):
        for idx, sample in enumerate(self.invalid_data_samples):
            with self.subTest(f"Invalid data sample {idx+1}", i=idx):
                with self.assertRaises(KeyError):
                    find_most_expensive_property(sample)

    def test_find_cheapest_property(self):
        cheapest = find_cheapest_property(self.properties)
        self.assertEqual(cheapest["id"], "P002", "Should match cheapest property ID number.")

    def test_find_cheapest_property_on_empty_list(self):
        cheapest = find_cheapest_property([])
        self.assertEqual(cheapest, {}, "Should find no cheapest property")

    def test_find_cheapest_property_raises_key_error_with_invalid_data(self):
        for idx, sample in enumerate(self.invalid_data_samples):
            with self.subTest(f"Invalid data sample {idx+1}", i=idx):
                with self.assertRaises(KeyError):
                    find_cheapest_property(sample)

    def test_count_properties_per_location(self):
        properties_per_location = find_properties_per_location(self.properties)
        self.assertEqual(properties_per_location, {"Sandton": 3, "Randburg": 2}, "Should find correct number of properties.")

    def test_find_properties_per_location_returns_empty_dictionary(self):
        properties_per_location = find_properties_per_location([])
        self.assertEqual(properties_per_location, {}, "Should find empty dictionary with empty list of properties.")

    def test_calculate_average_price_per_location(self):
        price_per_location = calculate_average_price_per_location(self.properties)
        self.assertEqual(
            price_per_location,
            {"Sandton": 1800000, "Randburg": 900000},
            "Should calculate the correct average prices for each location."
        )

    def test_calculate_average_price_per_location_with_empty_list(self):
        price_per_location = calculate_average_price_per_location([])
        self.assertEqual(price_per_location, {}, "Should find no average price per location.")

    def test_calculate_average_price_per_location_raises_key_error_with_invalid_data(self):
        for idx, sample in enumerate(self.invalid_data_samples):
            with self.subTest(f"Invalid data sample {idx+1}", i=idx):
                with self.assertRaises(KeyError):
                    calculate_average_price_per_location(sample)

    def test_filter_properties_by_minimum_price_matches_correct_properties(self):
        minimum_price = 1000000
        filtered_data = filter_properties_by_minimum_price(minimum_price, self.properties)

        ids = []
        for property in filtered_data:
            ids.append(property["id"])

        self.assertEqual(
            ids,
            ["P001", "P003", "P005"],
            f"Should return the IDs of properties meeting the minimum price of '{minimum_price}'."
        )

    def test_filter_properties_by_minimum_price_includes_threshold(self):
        threshold_minimum_price = 950_000
        filtered_data = filter_properties_by_minimum_price(threshold_minimum_price, self.properties)

        ids = []
        for property in filtered_data:
            ids.append(property["id"])

        self.assertEqual(
            ids,
            ["P001", "P003", "P004", "P005"],
            f"Should return the IDs of properties meeting the minimum price of '{threshold_minimum_price}'."
        )

    def test_filter_properties_by_minimum_price_on_empty_list(self):
        filtered_data = filter_properties_by_minimum_price(950000, [])
        self.assertEqual(filtered_data, [], "Should find no properties that match minimum price.")

    def test_filter_properties_by_minimum_price_raises_key_error_with_invalid_data(self):
        for idx, sample in enumerate(self.invalid_data_samples):
            with self.subTest(f"Invalid data sample {idx+1}", i=idx):
                with self.assertRaises(KeyError):
                    filter_properties_by_minimum_price(1000000, sample)

if __name__ == "__main__":
    unittest.main()
