import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	FileReadTool
)






@CrewBase
class UntitledProjectCrew:
    """UntitledProject crew"""

    
    @agent
    def financial_literacy_coach(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["financial_literacy_coach"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def loan_triage_officer(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["loan_triage_officer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def human_in_loop_coordinator(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["human_in_loop_coordinator"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    

    
    @task
    def financial_literacy_assessment(self) -> Task:
        return Task(
            config=self.tasks_config["financial_literacy_assessment"],
            markdown=False,
            
            
        )
    
    @task
    def loan_triage_assessment(self) -> Task:
        return Task(
            config=self.tasks_config["loan_triage_assessment"],
            markdown=False,
            
            
        )
    
    @task
    def human_officer_briefing(self) -> Task:
        return Task(
            config=self.tasks_config["human_officer_briefing"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the UntitledProject crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.hierarchical,
            verbose=True,


            manager_llm=LLM(model="openai/gpt-4o-mini"),


            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


