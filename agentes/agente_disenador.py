from crewai import Agent, Task, Crew
from dotenv import load_dotenv

load_dotenv()

class AgenteDisenador:
    def __init__(self):
        self.agente = Agent(
            role='Disenador de Muebles',
            goal='Crear disenos tecnicos',
            backstory='Eres un disenador experto',
            verbose=True,
            allow_delegation=False
        )
    
    def disenar_mueble(self, especificaciones):
        tarea = Task(
            description='Disena: ' + str(especificaciones),
            agent=self.agente,
            expected_output='Diseno tecnico'
        )
        crew = Crew(agents=[self.agente], tasks=[tarea], verbose=True)
        return crew.kickoff()