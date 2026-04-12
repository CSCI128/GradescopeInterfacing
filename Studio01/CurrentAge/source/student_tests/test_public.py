from autograder_utils.Decorators import Weight, Number
from autograder_platform.TestingFramework.Assertions import Assertions
from autograder_platform.config.Config import AutograderConfigurationProvider
from autograder_platform.StudentSubmissionImpl.Python.PythonSubmission import PythonSubmission
from autograder_platform.StudentSubmissionImpl.Python.Runners import PythonRunnerBuilder
from autograder_platform.Executors.Environment import ExecutionEnvironmentBuilder, getResults
from autograder_platform.Executors.Executor import Executor
from typing import List

class CurrentAgeTests(Assertions):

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
    @Weight(1.4284)
    def test_sample_execution(self):
        """Example Execution 1"""

        inputs = [
            "8",
            "24",
        ]

        outputs = [
            "17"
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.2)
    @Weight(1.4286)
    def test_sample_execution_2(self):
        """Example Execution 2"""

        inputs = [
            "64",
            "120",
        ]

        outputs = [
            "64"
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.3)
    @Weight(1.4286)
    def test_random_1(self):
        """Test Random 1"""

        inputs = [
            "16",
            "24",
        ]

        outputs = [
            "10"
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.4)
    @Weight(1.4286)
    def test_random_2(self):
        """Test Random 2"""

        inputs = [
            "88",
            "101",
        ]

        outputs = [
            "24"
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.5)
    @Weight(1.4286)
    def test_random_3(self):
        """Test Random 3"""

        inputs = [
            "32",
            "50",
        ]

        outputs = [
            "22"
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.6)
    @Weight(1.4286)
    def test_big_numbers(self):
        """Big Numbers"""

        inputs = [
            "8888888888888",
            "88888888888888",
        ]

        outputs = [
            "81111111111111"
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.7)
    @Weight(1.4286)
    def test_zero(self):
        """Test Zero"""

        inputs = [
            "0",
            "8",
        ]

        outputs = [
            "8"
        ]

        self.assertStdio(inputs, outputs)


