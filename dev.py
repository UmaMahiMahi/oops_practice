from oops import ProjectBlueprint
        
class HousePricePrediction(ProjectBlueprint):
    
    def __init__(self):
        print("INIT Function of House PRice Prediction CLass")
        
    def registration(self):
        print("Registration funtion of HousePricePrediction Class")
        
    def login(self):                                           # Public Method
        print("Login Function of HousePricePrediction Class")
        
    def forget_password(self):                                 # Abstract Method    
        print("Forget Password Function of HousePricePrediction Class")
        
    def predict_price(self):
        print("Predict Price Function of HousePricePrediction Class")
        
        
class HomeLoanPrediction(ProjectBlueprint):
    
    def __init__(self):
        print("INIT Function of House HomeLoanPrediction CLass")
        
    def registration(self):
        print("Registration funtion of HomeLoanPrediction Class")
        
    def login(self):                                           # Public Method
        print("Login Function of HomeLoanPrediction Class")
        
    def forget_password(self):                                 # Abstract Method    
        print("Forget Password Function of HomeLoanPrediction Class")
        
    def get_loan_status(self):
        print("Loan Status Function of HomeLoanPrediction Clas")
        
        
hpp_Obj = HousePricePrediction()
hpp_Obj.predict_price()

print("*"*60)
Obj = HomeLoanPrediction()
Obj.login()
Obj.forget_password()
Obj.registration()

