import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	SerperDevTool,
	FileReadTool,
	ScrapeWebsiteTool,
	VisionTool,
	ScrapeElementFromWebsiteTool,
	OCRTool,
	DallETool,
	ArxivPaperTool
)






@CrewBase
class RajgptEliteAiOrchestrationSystemCrew:
    """RajgptEliteAiOrchestrationSystem crew"""

    
    @agent
    def strategic_planning_agent(self) -> Agent:

        
        return Agent(
            config=self.agents_config["strategic_planning_agent"],
            
            
            tools=[

            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="anthropic.claude-3-5-sonnet-20241022-v2:0",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def research_intelligence_agent(self) -> Agent:

        
        return Agent(
            config=self.agents_config["research_intelligence_agent"],
            
            
            tools=[
				SerperDevTool(),
				ScrapeElementFromWebsiteTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="anthropic.claude-3-5-sonnet-20241022-v2:0",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def code_development_agent(self) -> Agent:

        
        return Agent(
            config=self.agents_config["code_development_agent"],
            
            
            tools=[
				FileReadTool(),
				ScrapeElementFromWebsiteTool(),
				SerperDevTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="anthropic.claude-3-5-sonnet-20241022-v2:0",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def execution_operations_agent(self) -> Agent:

        
        return Agent(
            config=self.agents_config["execution_operations_agent"],
            
            
            tools=[
				ScrapeWebsiteTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="anthropic.claude-3-5-sonnet-20241022-v2:0",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def data_analysis_insights_agent(self) -> Agent:

        
        return Agent(
            config=self.agents_config["data_analysis_insights_agent"],
            
            
            tools=[
				VisionTool(),
				OCRTool(),
				DallETool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="anthropic.claude-3-5-sonnet-20241022-v2:0",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def advanced_reasoning_ai_orchestrator(self) -> Agent:

        
        return Agent(
            config=self.agents_config["advanced_reasoning_ai_orchestrator"],
            
            
            tools=[
				ArxivPaperTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="anthropic.claude-3-5-sonnet-20241022-v2:0",
                temperature=0.7,
            ),
            
        )
    

    
    @task
    def strategic_planning_task(self) -> Task:
        return Task(
            config=self.tasks_config["strategic_planning_task"],
            markdown=False,
            
            
        )
    
    @task
    def research_and_intelligence_gathering(self) -> Task:
        return Task(
            config=self.tasks_config["research_and_intelligence_gathering"],
            markdown=False,
            
            
        )
    
    @task
    def code_development_and_implementation(self) -> Task:
        return Task(
            config=self.tasks_config["code_development_and_implementation"],
            markdown=False,
            
            
        )
    
    @task
    def system_integration_and_execution(self) -> Task:
        return Task(
            config=self.tasks_config["system_integration_and_execution"],
            markdown=False,
            
            
        )
    
    @task
    def final_analysis_and_strategic_insights(self) -> Task:
        return Task(
            config=self.tasks_config["final_analysis_and_strategic_insights"],
            markdown=False,
            
            
        )
    
    @task
    def advanced_ai_meta_analysis_and_optimization(self) -> Task:
        return Task(
            config=self.tasks_config["advanced_ai_meta_analysis_and_optimization"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the RajgptEliteAiOrchestrationSystem crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )

    def _load_response_format(self, name):
        with open(os.path.join(self.base_directory, "config", f"{name}.json")) as f:
            json_schema = json.loads(f.read())

        return SchemaConverter.build(json_schema)
