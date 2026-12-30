import os
import random
from datetime import date

import numpy as np
import pandas as pd
from faker import Faker

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
Faker.seed(SEED)
fake = Faker()

NUM_RECORDS = 50000

# ICD-10 category for each diagnosis
diagnosis_codes = {
    "Diabetes": "E11",
    "Hypertension": "I10",
    "Heart Disease": "I25",
    "Cancer": "C50",
    "Asthma": "J45"
}

provider_types = ["Hospital", "Clinic", "Specialist"]

# Set each patient's and provider's details once, so they stay the same on every claim
patients = {
    f"PAT{i}": (random.randint(18, 85), random.choice(["M", "F"]))
    for i in range(1000, 5001)
}
providers = {f"PRV{i}": random.choice(provider_types) for i in range(100, 501)}

patient_ids = list(patients)
provider_ids = list(providers)
diagnoses = list(diagnosis_codes)

data = []

for i in range(NUM_RECORDS):
    patient_id = random.choice(patient_ids)
    provider_id = random.choice(provider_ids)
    diagnosis = random.choice(diagnoses)
    age, gender = patients[patient_id]
    data.append({
        "claim_id": f"CLM{i+1}",
        "patient_id": patient_id,
        "provider_id": provider_id,
        "provider_type": providers[provider_id],
        "diagnosis": diagnosis,
        "diagnosis_code": diagnosis_codes[diagnosis],
        "claim_amount": np.round(np.random.gamma(2, 3000), 2),
        "service_date": fake.date_between(start_date=date(2024, 1, 1), end_date=date(2025, 12, 31)),
        "patient_age": age,
        "gender": gender
    })

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

df = pd.DataFrame(data)
df.to_csv("data/raw/claims_raw.csv", index=False)
print("Synthetic claims data generated.")
