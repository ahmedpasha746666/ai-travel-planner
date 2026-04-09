from langchain_core.messages import HumanMessage,AIMessage
from src.chain.itineary import generate_itineary
from src.utils.logger import get_logger
from src.utils.custom_exception import CustomException

logger = get_logger(__name__)


class TravelPlanner:
    def __init__(self):
        self.messages=[]
        self.city=""
        self.interests=[]
        self.itineary=""

        logger.info("TravelPlanner initialized......")
    
    def set_city(self,city:str):
        try:
            self.city=city
            self.messages.append(HumanMessage(content=city))
            logger.info(f"city set successfully : {city}")

        except Exception as e:
            logger.error(f"Error setting city: {e}")
            raise CustomException("Failed to set city", e)
        
    def set_interest(self,interest:str):
        try:
            self.interests=[i.strip() for i in interest.split(",")]
            self.messages.append(HumanMessage(content=interest))
            logger.info(f"interest set successfully : {interest}")

        except Exception as e:
            logger.error(f"Error setting interest: {e}")
            raise CustomException("Failed to set interest", e)
        
    def create_itineary(self):
        try:
            self.itineary=generate_itineary(self.city,self.interests)
            self.messages.append(AIMessage(content=self.itineary))
            logger.info("itineary created successfully")
            return self.itineary

        except Exception as e:
            logger.error(f"Error creating itineary: {e}")
            raise CustomException("Failed to create itineary", e)