class TestCaseRunner:

    @staticmethod
    def evaluate(actual_output, expected_output):

        actual = actual_output.strip()

        expected = expected_output.strip()

        if actual == expected:

            return {

                "passed": True,

                "score": 100

            }

        return {

            "passed": False,

            "score": 0

        }