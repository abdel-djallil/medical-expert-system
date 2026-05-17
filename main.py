from diagnosis_engine import MedicalExpertSystem, Symptom

engine = MedicalExpertSystem()

engine.reset()

print("=== MEDICAL EXPERT SYSTEM ===")

fever = input("Fever? (yes/no): ").lower()
cough = input("Cough? (yes/no): ").lower()
fatigue = input("Fatigue? (yes/no): ").lower()
headache = input("Headache? (yes/no): ").lower()
nausea = input("Nausea? (yes/no): ").lower()

engine.declare(Symptom(fever=fever == "yes"))
engine.declare(Symptom(cough=cough == "yes"))
engine.declare(Symptom(fatigue=fatigue == "yes"))
engine.declare(Symptom(headache=headache == "yes"))
engine.declare(Symptom(nausea=nausea == "yes"))

engine.run()