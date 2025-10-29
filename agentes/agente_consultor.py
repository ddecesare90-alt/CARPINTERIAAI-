from crewai import Agent, Task, Crew
from dotenv import load_dotenv

load_dotenv()

class AgenteConsultor:
    def __init__(self):
        self.agente = Agent(
            role='Consultor de Carpinteria',
            goal='Entender las necesidades del cliente',
            backstory='Eres un consultor experto en carpinteria',
            verbose=True,
            allow_delegation=False
        )
    
    def consultar_cliente(self, input_inicial):
        tarea = Task(
            description='El cliente dijo: ' + input_inicial,
            agent=self.agente,
            expected_output='Informacion del mueble'
        )
        
        crew = Crew(
            agents=[self.agente],
            tasks=[tarea],
            verbose=True
        )
        
        return crew.kickoff()