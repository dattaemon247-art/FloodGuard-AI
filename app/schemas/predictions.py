from pydantic import BaseModel,Field, field_validator,model_validator,ConfigDict
from typing import Optional

class PredictionCreate(BaseModel):
    location : str = Field(min_length=2, max_length=100) 
    rainfall : float = Field(ge=0, description= "Rainfall in Milimeters.")
    river_water_level : float = Field(ge=0)
    humidity : float = Field(ge= 0 ,le=100)

    #Before Validator 
    @field_validator('location',mode='before')
    @classmethod
    def clean_location(cls,value):
        if isinstance(value,str):
            value = value.strip()

        return value

    @field_validator('location')
    @classmethod
    def clean_loc(cls,value):
        if not value.replace(' ','').isalpha():
            raise ValueError(
                'Invalid Location..'
            )

        return value

    #after validator --> default mode
    @field_validator('rainfall')
    @classmethod
    def validate_rainfall(cls,value):

        if value>1000:
            raise ValueError(
                "Rainfall Cannot exceed 1000 mm."
            )

        return value


    @field_validator('river_water_level',mode= 'after')
    @classmethod
    def clean_wt_lev(cls,value):

        if value <0 or value >15:
            raise ValueError(
                "River water level must be in range 0 ro 15."
            )
        return value

    @field_validator('humidity', mode='after')
    @classmethod
    def clean_hum(cls,value):

        if value < 0 or value > 100:
            raise ValueError(
                'Humidity must be in range 0 to 100.'
            )

        return value


    #model validator --> after mode
    @model_validator(mode='after')
    def validate_flood_condition(self):

        if self.rainfall > 200 and self.river_water_level < 5:
            raise ValueError(
                "If Rainfall is greater than 200 then water level to be at least 5 mm."
            )

        return self

    @model_validator(mode='after')

    def validate_humidity(self):
        if self.humidity > 90 and self.rainfall < 50:
            raise ValueError(
                'If Humidity is greater than 90 than rainfall is to at least 50mm.'
            )

        return self

    # @model_validator(mode= 'after')

    # def validate_loc(self):
    #     if self.river_water_level > 10 and self.location == None:
    #         raise ValueError(
    #             'If '
    #         )




class PredictionUpdate(BaseModel):
    location : str | None = None ## Here None = None is used to make the field optional 
    rainfall : float | None = Field(default= None, ge=0)
    river_water_level : float | None = Field(default= None, ge=0)
    humidity : float | None =  Field(default= None, ge=0, le=100)



class PredictionResponse(BaseModel):
    id : int
    location : str
    rainfall : float
    river_water_level : float
    humidity : float
    user_id : int | None = 0

    model_config = ConfigDict(from_attributes=True)
