from autograder_utils.Decorators import Weight, Number
from autograder_platform.TestingFramework.Assertions import Assertions
from autograder_platform.config.Config import AutograderConfigurationProvider
from autograder_platform.StudentSubmissionImpl.Python.PythonSubmission import PythonSubmission
from autograder_platform.StudentSubmissionImpl.Python.Runners import PythonRunnerBuilder
from autograder_platform.Executors.Environment import ExecutionEnvironmentBuilder, getResults
from autograder_platform.Executors.Executor import Executor
from typing import List

class ArithmeticTests(Assertions):

    @classmethod
    def setUpClass(cls):
        cls.config = AutograderConfigurationProvider.get()

        cls.submission = PythonSubmission()\
            .setSubmissionRoot(cls.config.config.student_submission_directory)\
            .load()\
            .build()\
            .validate()

    def setUp(self):
        self.environmentBuilder = ExecutionEnvironmentBuilder()\
            .setTimeout(5)

    def assertStdio(self, inputs: List[str], expectedOutputs: List[str]):
        environment = self.environmentBuilder\
            .setStdin(inputs)\
            .build()

        runner = PythonRunnerBuilder(self.submission)\
            .setEntrypoint(module=True)\
            .build()

        Executor.execute(environment, runner)

        actualOutput = getResults(environment).stdout

        self.assertCorrectNumberOfOutputLines(expectedOutputs, actualOutput)

        self.assertEqual(expectedOutputs, actualOutput)

    @Number(1.1)
    @Weight(1)
    def test_sample_execution(self):
        """Example Execution 1"""

        inputs = [
            "2",
            "1",
        ]

        outputs = [
            "4",
            "4",
            "1",
            "1",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.2)
    @Weight(1.5)
    def test_positive_numbers_1(self):
        """Positive Numbers 1"""

        inputs = [
            "4",
            "3",
        ]

        outputs = [
            "24",
            "16",
            "9",
            "1",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.3)
    @Weight(1.5)
    def test_mixed_numbers_1(self):
        """Mixed Numbers 1"""

        inputs = [
            "6",
            "-5",
        ]

        outputs = [
            "-60",
            "36",
            "25",
            "121",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.4)
    @Weight(1.5)
    def test_negative_numbers_1(self):
        """Negative Numbers 1"""

        inputs = [
            "-1",
            "-1",
        ]

        outputs = [
            "2",
            "1",
            "1",
            "0",
        ]

        self.assertStdio(inputs, outputs)


    @Number(1.5)
    @Weight(1.5)
    def test_zeros(self):
        """All Zeros"""

        inputs = [
            "0",
            "0",
        ]

        outputs = [
            "0",
            "0",
            "0",
            "0",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.6)
    @Weight(1.5)
    def test_large_positive(self):
        """Large Positive"""

        inputs = [
            "1",
            "100",
        ]

        outputs = [
            "200",
            "1",
            "10000",
            "9801",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.7)
    @Weight(1.5)
    def test_large_negative(self):
        """Large Negative Numbers"""

        inputs = [
            "-1000",
            "-9",
        ]

        outputs = [
            "18000",
            "1000000",
            "81",
            "982081",
        ]

        self.assertStdio(inputs, outputs)

