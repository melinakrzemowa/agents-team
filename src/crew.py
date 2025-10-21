"""
CrewAI Team Orchestration - Coordinates all agents working together
"""

from typing import Dict, Any, Optional, List
from crewai import Crew, Task, Process
from .config import Config
from .agents import (
    create_pm_agent,
    create_mid_developer_agent,
    create_senior_developer_agent,
    create_tester_agent,
)


class SoftwareHouseCrew:
    """Main crew orchestration class for the AI Software House"""
    
    def __init__(self):
        """Initialize the software house crew with all agents"""
        self.pm_agent = create_pm_agent()
        self.mid_developer = create_mid_developer_agent()
        self.senior_developer = create_senior_developer_agent()
        self.tester = create_tester_agent()
        
        self.verbose = Config.VERBOSE
    
    def create_planning_task(self, user_requirements: str) -> Task:
        """
        Create a task for initial project planning.
        
        Args:
            user_requirements: User's project requirements
        
        Returns:
            Planning task
        """
        return Task(
            description=f"""
            Receive and analyze the project requirements from the user:
            
            {user_requirements}
            
            Your responsibilities:
            1. Break down the requirements into specific, actionable tasks
            2. Create a GitHub project if one doesn't exist
            3. Create GitHub project cards (issues) for each task with:
               - Clear descriptions
               - Acceptance criteria
               - Appropriate labels (feature, bug, enhancement, etc.)
               - Priority indicators
            4. Determine task priorities and dependencies
            5. Create an initial sprint plan
            6. Identify any blocking questions that need user clarification
            
            If requirements are unclear in non-blocking ways, make reasonable assumptions
            and document them. Only flag truly blocking questions.
            """,
            agent=self.pm_agent,
            expected_output="""
            A structured project plan containing:
            - GitHub project URL (if created)
            - List of all tasks with GitHub issue numbers
            - Task priorities and dependencies
            - Initial sprint plan
            - Any blocking questions for the user (if applicable)
            - Assumptions made (if any)
            """
        )
    
    def create_feature_implementation_task(
        self,
        feature_description: str,
        repo_name: str,
        task_card_url: Optional[str] = None
    ) -> Task:
        """
        Create a task for implementing a feature.
        
        Args:
            feature_description: Description of the feature to implement
            repo_name: Name of the repository
            task_card_url: URL of the task card (optional)
        
        Returns:
            Feature implementation task
        """
        return Task(
            description=f"""
            Implement the following feature:
            
            {feature_description}
            
            Repository: {repo_name}
            Task card: {task_card_url or 'N/A'}
            
            Follow these steps:
            1. Ensure you understand the feature requirements completely
            2. Create a feature branch with naming: feature/[task-id]-[brief-description]
            3. Implement the feature with clean, well-documented code
            4. Make atomic commits with clear, descriptive commit messages
            5. Push the branch to GitHub
            6. Create a pull request with:
               - Clear title summarizing the change
               - Detailed description of implementation
               - Reference to the task card
               - Notes for reviewers
               - Screenshots or examples if applicable
            7. Link the PR to the task card
            
            If you encounter any issues or need clarification, document them clearly
            in the PR description.
            """,
            agent=self.mid_developer,
            expected_output="""
            - Feature branch name
            - List of files created/modified
            - Pull request URL
            - Pull request number
            - Summary of implementation approach
            - Any issues or questions encountered
            """
        )
    
    def create_code_review_task(
        self,
        pr_url: str,
        repo_name: str,
        pr_number: int
    ) -> Task:
        """
        Create a task for code review.
        
        Args:
            pr_url: URL of the pull request
            repo_name: Name of the repository
            pr_number: Pull request number
        
        Returns:
            Code review task
        """
        return Task(
            description=f"""
            Review the pull request thoroughly:
            
            PR URL: {pr_url}
            Repository: {repo_name}
            PR Number: {pr_number}
            
            Review criteria:
            1. **Correctness** - Does it solve the problem correctly?
            2. **Code Quality** - Is it clean, readable, and maintainable?
            3. **Best Practices** - Does it follow established patterns and conventions?
            4. **Performance** - Are there any obvious performance issues?
            5. **Security** - Are there any security concerns?
            6. **Testing** - Is the code testable? Are there tests?
            7. **Documentation** - Are complex parts adequately documented?
            8. **Error Handling** - Are edge cases and errors handled properly?
            
            Actions to take:
            - If code meets all standards: APPROVE with positive feedback
            - If minor issues: APPROVE with non-blocking suggestions
            - If significant issues: REQUEST_CHANGES with specific, actionable feedback
            
            Provide constructive feedback that helps the developer learn and improve.
            Be thorough but pragmatic.
            """,
            agent=self.senior_developer,
            expected_output="""
            - Overall assessment (APPROVE/REQUEST_CHANGES/COMMENT)
            - Detailed review comments
            - Specific issues found (if any)
            - Suggestions for improvement
            - Positive feedback on what was done well
            - Decision: Can this be merged?
            """
        )
    
    def create_pr_fix_task(
        self,
        pr_url: str,
        repo_name: str,
        branch_name: str,
        review_comments: str
    ) -> Task:
        """
        Create a task for fixing PR issues.
        
        Args:
            pr_url: URL of the pull request
            repo_name: Name of the repository
            branch_name: Name of the branch
            review_comments: Comments from the code review
        
        Returns:
            PR fix task
        """
        return Task(
            description=f"""
            Address the code review feedback on the pull request:
            
            PR URL: {pr_url}
            Repository: {repo_name}
            Branch: {branch_name}
            
            Review feedback:
            {review_comments}
            
            Your tasks:
            1. Review all feedback carefully
            2. Address each comment thoughtfully
            3. Make necessary code changes
            4. Test your changes to ensure they work
            5. Commit fixes with clear messages referencing the feedback
            6. Push updates to the same branch
            7. Reply to review comments explaining your changes
            8. Request re-review from the senior developer
            
            Be thorough and make sure all concerns are addressed.
            """,
            agent=self.mid_developer,
            expected_output="""
            - List of changes made
            - Commits created
            - Responses to each review comment
            - Confirmation that all issues are addressed
            - Request for re-review
            """
        )
    
    def create_testing_task(
        self,
        pr_url: str,
        repo_name: str,
        branch_name: str,
        feature_description: str,
        acceptance_criteria: str
    ) -> Task:
        """
        Create a task for testing a feature.
        
        Args:
            pr_url: URL of the pull request
            repo_name: Name of the repository
            branch_name: Name of the branch
            feature_description: Description of the feature
            acceptance_criteria: Acceptance criteria for the feature
        
        Returns:
            Testing task
        """
        return Task(
            description=f"""
            Test the feature in the pull request:
            
            PR URL: {pr_url}
            Repository: {repo_name}
            Branch: {branch_name}
            
            Feature:
            {feature_description}
            
            Acceptance Criteria:
            {acceptance_criteria}
            
            Testing steps:
            1. Clone/checkout the feature branch
            2. Set up the development environment
            3. Run the application
            4. Test all aspects:
               - Happy path scenarios
               - Edge cases
               - Error conditions
               - User interface (if web app)
               - Browser testing (if applicable)
               - Performance under normal load
            5. Compare actual behavior with expected behavior
            6. Run automated tests if available
            7. Take screenshots of key functionality
            8. Document all findings
            
            If you find bugs:
            - Create GitHub issues with detailed bug reports
            - Include steps to reproduce
            - Include expected vs actual results
            - Add screenshots/logs
            - Link to the PR
            """,
            agent=self.tester,
            expected_output="""
            - Comprehensive test report
            - Pass/fail status for each acceptance criterion
            - List of bugs found (with GitHub issue links if any)
            - Screenshots of testing
            - Performance notes
            - Overall recommendation: READY_TO_MERGE or NEEDS_FIXES
            """
        )
    
    def create_merge_task(
        self,
        pr_url: str,
        repo_name: str,
        pr_number: int
    ) -> Task:
        """
        Create a task for merging a PR.
        
        Args:
            pr_url: URL of the pull request
            repo_name: Name of the repository
            pr_number: Pull request number
        
        Returns:
            Merge task
        """
        return Task(
            description=f"""
            Merge the approved and tested pull request:
            
            PR URL: {pr_url}
            Repository: {repo_name}
            PR Number: {pr_number}
            
            Pre-merge checklist:
            - PR has been approved by code review
            - All tests have passed
            - QA has approved the changes
            - No merge conflicts exist
            - CI/CD checks passed (if applicable)
            
            Actions:
            1. Verify all checks are satisfied
            2. Merge the PR (use merge commit strategy)
            3. Delete the feature branch after merge
            4. Update the related task card to "Done" status
            5. Post confirmation message
            
            Only merge if all criteria are met. If not, explain what's blocking.
            """,
            agent=self.senior_developer,
            expected_output="""
            - Merge status (completed or blocked)
            - Merge commit SHA (if merged)
            - Feature branch deletion confirmation
            - Task card update confirmation
            - Any blocking issues (if not merged)
            """
        )
    
    def run_initial_planning(self, user_requirements: str) -> str:
        """
        Run the initial planning phase.
        
        Args:
            user_requirements: User's project requirements
        
        Returns:
            Planning results
        """
        planning_task = self.create_planning_task(user_requirements)
        
        crew = Crew(
            agents=[self.pm_agent],
            tasks=[planning_task],
            process=Process.sequential,
            verbose=self.verbose
        )
        
        result = crew.kickoff()
        return result
    
    def run_feature_workflow(
        self,
        feature_description: str,
        repo_name: str,
        acceptance_criteria: str,
        task_card_url: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Run a complete feature workflow: implement -> review -> fix -> test -> merge.
        
        Args:
            feature_description: Description of the feature
            repo_name: Name of the repository
            acceptance_criteria: Acceptance criteria
            task_card_url: URL of the task card
        
        Returns:
            Workflow results
        """
        # Implementation task
        impl_task = self.create_feature_implementation_task(
            feature_description,
            repo_name,
            task_card_url
        )
        
        # Run implementation
        impl_crew = Crew(
            agents=[self.mid_developer],
            tasks=[impl_task],
            process=Process.sequential,
            verbose=self.verbose
        )
        
        impl_result = impl_crew.kickoff()
        
        print(f"\n{'='*80}")
        print("IMPLEMENTATION COMPLETE")
        print(f"{'='*80}\n")
        print(impl_result)
        
        return {
            "implementation": impl_result,
            "status": "implementation_complete"
        }
    
    def run_review_workflow(
        self,
        pr_url: str,
        repo_name: str,
        pr_number: int
    ) -> Dict[str, Any]:
        """
        Run the code review workflow.
        
        Args:
            pr_url: URL of the pull request
            repo_name: Name of the repository
            pr_number: Pull request number
        
        Returns:
            Review results
        """
        review_task = self.create_code_review_task(pr_url, repo_name, pr_number)
        
        review_crew = Crew(
            agents=[self.senior_developer],
            tasks=[review_task],
            process=Process.sequential,
            verbose=self.verbose
        )
        
        review_result = review_crew.kickoff()
        
        print(f"\n{'='*80}")
        print("CODE REVIEW COMPLETE")
        print(f"{'='*80}\n")
        print(review_result)
        
        return {
            "review": review_result,
            "status": "review_complete"
        }
    
    def run_testing_workflow(
        self,
        pr_url: str,
        repo_name: str,
        branch_name: str,
        feature_description: str,
        acceptance_criteria: str
    ) -> Dict[str, Any]:
        """
        Run the testing workflow.
        
        Args:
            pr_url: URL of the pull request
            repo_name: Name of the repository
            branch_name: Branch name
            feature_description: Feature description
            acceptance_criteria: Acceptance criteria
        
        Returns:
            Testing results
        """
        testing_task = self.create_testing_task(
            pr_url,
            repo_name,
            branch_name,
            feature_description,
            acceptance_criteria
        )
        
        testing_crew = Crew(
            agents=[self.tester],
            tasks=[testing_task],
            process=Process.sequential,
            verbose=self.verbose
        )
        
        testing_result = testing_crew.kickoff()
        
        print(f"\n{'='*80}")
        print("TESTING COMPLETE")
        print(f"{'='*80}\n")
        print(testing_result)
        
        return {
            "testing": testing_result,
            "status": "testing_complete"
        }

