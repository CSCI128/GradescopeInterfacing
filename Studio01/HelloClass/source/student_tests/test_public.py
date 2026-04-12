from autograder_utils.Decorators import Weight, Number
from autograder_platform.TestingFramework.Assertions import Assertions
from autograder_platform.config.Config import AutograderConfigurationProvider
from autograder_platform.StudentSubmissionImpl.Python.PythonSubmission import PythonSubmission
from autograder_platform.StudentSubmissionImpl.Python.Runners import PythonRunnerBuilder
from autograder_platform.Executors.Environment import ExecutionEnvironmentBuilder, getResults
from autograder_platform.Executors.Executor import Executor

class TestHelloClass(Assertions):
    @classmethod
    def setUpClass(cls):
        cls.autograderConfig = AutograderConfigurationProvider.get()

        cls.submission = PythonSubmission()\
            .setSubmissionRoot(cls.autograderConfig.config.student_submission_directory)\
            .load()\
            .build()\
            .validate()

    def setUp(self):
        self.environmentBuilder = ExecutionEnvironmentBuilder()\
            .setTimeout(5)

    @Number(1.0)
    @Weight(10)
    def testHelloClassPrinted(self):
        """'Hello Class' printed 3 times"""

        runner = PythonRunnerBuilder(self.submission)\
            .setEntrypoint(module=True)\
            .build()

        environment = self.environmentBuilder.build()

        Executor.execute(environment, runner)

        expected = ["Hello Class!"] * 3

        actual = getResults(environment).stdout

        self.assertCorrectNumberOfOutputLines(expected, actual)

        self.assertEqual(expected, actual)

