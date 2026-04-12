from autograder_utils.Decorators import Weight, Number
from autograder_platform.TestingFramework.Assertions import Assertions
from autograder_platform.config.Config import AutograderConfigurationProvider
from autograder_platform.StudentSubmissionImpl.Python.PythonSubmission import PythonSubmission
from autograder_platform.StudentSubmissionImpl.Python.Runners import PythonRunnerBuilder
from autograder_platform.Executors.Environment import ExecutionEnvironmentBuilder, getResults
from autograder_platform.Executors.Executor import Executor
from typing import List

class SpeedCalculatorTests(Assertions):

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
    @Weight(2)
    def test_sample_execution(self):
        """Example Execution 1"""

        inputs = [
            "8",
            "16",
        ]

        outputs = [
            "You will reach your destination in 2 hour(s)."
        ]

        self.assertStdio(inputs, outputs)
    @Number(1.2)
    @Weight(2)
    def test_sample_execution_2(self):
        """Division is still nice"""

        inputs = [
            "8",
            "2",
        ]

        outputs = [
            "You will reach your destination in 0 hour(s)."
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.3)
    @Weight(2)
    def test_random_1(self):
        """Need Integer Div"""

        inputs = [
            "10",
            "503",
        ]

        outputs = [
            "You will reach your destination in 50 hour(s)."
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.4)
    @Weight(2)
    def test_random_2(self):
        """Need Integer Div 2"""

        inputs = [
            "135",
            "3",
        ]

        outputs = [
            "You will reach your destination in 0 hour(s)."
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.5)
    @Weight(2)
    def test_random_3(self):
        """Test Large Numbers"""

        inputs = [
            "99999999999",
            "8888888888888888888888",
        ]

        outputs = [
            "You will reach your destination in 88888888889 hour(s)."
        ]

        self.assertStdio(inputs, outputs)


   
