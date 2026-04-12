from autograder_utils.Decorators import Number, Weight
from autograder_platform.TestingFramework.Assertions import Assertions
from autograder_platform.config.Config import AutograderConfigurationProvider
from autograder_platform.StudentSubmissionImpl.Python.PythonSubmission import PythonSubmission
from autograder_platform.StudentSubmissionImpl.Python.Runners import PythonRunnerBuilder
from autograder_platform.Executors.Environment import ExecutionEnvironmentBuilder, getResults
from autograder_platform.Executors.Executor import Executor
from typing import List


class ChocolateBarTests(Assertions):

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
    @Weight(1.66)
    def test_sample_execution(self):
        """Example Execution 1"""

        inputs = [
            "2",
            "2",
        ]

        outputs = [
            "3",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.2)
    @Weight(1.66)
    def test_same_numbers(self):
        """Same Numbers"""

        inputs = [
            "1",
            "1",
        ]

        outputs = [
            "0",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.3)
    @Weight(1.67)
    def test_different_numbers_1(self):
        """Different Numbers 1"""

        inputs = [
            "1",
            "3",
        ]

        outputs = [
            "2",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.4)
    @Weight(1.67)
    def test_different_numbers_2(self):
        """Different Numbers 2"""

        inputs = [
            "6",
            "3",
        ]

        outputs = [
            "17",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.5)
    @Weight(1.67)
    def test_large_numbers(self):
        """Large Numbers"""

        inputs = [
            "456",
            "78",
        ]

        outputs = [
            "35567",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.6)
    @Weight(1.67)
    def test_different_numbers_3(self):
        """Different Numbers 3"""

        inputs = [
            "4",
            "1",
        ]

        outputs = [
            "3",
        ]

        self.assertStdio(inputs, outputs)

