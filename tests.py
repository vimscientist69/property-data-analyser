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

    def test_calc_avg_price(self):
        correct_avg_price = 1440000
        prices = [property["price"] for property in self.properties]
        avg_price = calculate_average_price(prices)
        self.assertEqual(avg_price, correct_avg_price, f"Avg price should be {correct_avg_price}.")

    def test_calc_avg_price_empty_list(self):
        avg_price = calculate_average_price([])
        self.assertEqual(avg_price, 0, f"Avg price should be 0.")

    def test_calc_avg_price_w_invalid_data(self):
        for sample in self.invalid_data_samples:
            with self.assertRaises(KeyError):
                prices = [property["price"] for property in sample]

    def test_find_most_expensive_property(self):
        most_expensive_property = find_most_expensive_property(self.properties)
        self.assertEqual(most_expensive_property["id"], "P003", "Should match most expensive property ID number.")

    def test_find_most_expensive_property_empty_list(self):
        most_expensive_property = find_most_expensive_property([])
        self.assertEqual(most_expensive_property, {}, "Should find no property.")

    def test_find_most_expensive_property_w_invalid_data(self):
        for sample in self.invalid_data_samples:
            with self.assertRaises(KeyError):
                find_most_expensive_property(sample)

    def test_cheapest_property(self):
        cheapest = find_cheapest_property(self.properties)
        self.assertEqual(cheapest["id"], "P002", "Should match cheapest property ID number.")

    def test_cheapest_property_empty_list(self):
        cheapest = find_cheapest_property([])
        self.assertEqual(cheapest, {}, "Should find no cheapest property")

    def test_cheapest_property_w_invalid_data(self):
        for sample in self.invalid_data_samples:
            with self.assertRaises(KeyError):
                find_cheapest_property(sample)

    def test_find_properties_per_location(self):
        properties_per_location = find_properties_per_location(self.properties)
        self.assertEqual(properties_per_location["Sandton"], 3, "Should find correct number of properties in Sandton")
        self.assertEqual(properties_per_location["Randburg"], 2, "Should find correct number of properties in Randburg")

    def test_find_properties_per_location_empty_list(self):
        properties_per_location = find_properties_per_location([])
        self.assertEqual(properties_per_location, {}, "Should be empty dict with empty list of properties.")

    def test_cheapest_properties_per_location_w_invalid_data(self):
        for sample in self.invalid_data_samples:
            with self.assertRaises(KeyError):
                find_properties_per_location(sample)

    def test_calculate_average_price_per_location(self):
        price_per_location = calculate_average_price_per_location(self.properties)
        self.assertEqual(price_per_location["Sandton"], 1800000, "Should match average price in Sandton.")
        self.assertEqual(price_per_location["Randburg"], 900000, "Should match average price in Randburg.")

    def test_calculate_average_price_per_location_empty_list(self):
        price_per_location = calculate_average_price_per_location([])
        self.assertEqual(price_per_location, {})

    def test_calculate_average_price_per_location_w_invalid_data(self):
        for sample in self.invalid_data_samples:
            with self.assertRaises(KeyError):
                calculate_average_price_per_location(sample)

    def test_filter_properties_by_minimum_price(self):
        minimum_price = 1000000
        filtered_data = filter_properties_by_minimum_price(minimum_price, self.properties)

        ids = []
        for property in filtered_data:
            ids.append(property["id"])

        print(ids)
        self.assertNotEqual(ids, ["P002", "P004"], "Shouldn't match disqualifying ids.")

    def test_filter_properties_by_minimum_price_on_empty_list(self):
        minimum_price = 1000000
        filtered_data = filter_properties_by_minimum_price(minimum_price, [])

        self.assertEqual(filtered_data, [], "Should find no properties that match minimum price.")

    def test_filter_properties_by_minimum_price_w_invalid_data(self):
        for sample in self.invalid_data_samples:
            with self.assertRaises(KeyError):
                filter_properties_by_minimum_price(1000000, sample)

    def test_calculate_average_price_per_location(self):
        price_per_location = calculate_average_price_per_location(self.properties)
        self.assertEqual(price_per_location["Sandton"], 1800000, "Should match average price in Sandton.")
        self.assertEqual(price_per_location["Randburg"], 900000, "Should match average price in Randburg.")

    def test_calculate_average_price_per_location_on_empty_list(self):
        price_per_location = calculate_average_price_per_location([])
        self.assertEqual(price_per_location, {}, "Should find no average price per location.")

    def test_calculate_average_price_per_location_w_invalid_data(self):
        for sample in self.invalid_data_samples:
            with self.assertRaises(KeyError):
                calculate_average_price_per_location(sample)

if __name__ == "__main__":
    unittest.main()
