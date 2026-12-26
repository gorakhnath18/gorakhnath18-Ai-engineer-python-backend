class Solution(object):
    def convertTemperature(self, celsius):
        """
        Converts temperature from Celsius to Kelvin and Fahrenheit.
        :type celsius: float
        :rtype: List[float]
        """
        # Step 1: Convert Celsius to Kelvin using the formula: K = C + 273.15
        kelvin = celsius + 273.15

        # Step 2: Convert Celsius to Fahrenheit using the formula: F = C * 1.80 + 32.00
        fahrenheit = celsius * 1.80 + 32.00

        # Step 3: Return both values as a list [kelvin, fahrenheit]
        return [kelvin, fahrenheit]


solution = Solution()
print(solution.convertTemperature(36.5))