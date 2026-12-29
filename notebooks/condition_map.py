"""
Comorbidity mapping for the ICU admission ML project.

Each condition lists the exact diagnosis texts (from InternalDiagnosis1-12 in
IP_Data_De-identified.sav) that count as that condition. All 59 distinct texts
found among hospitalised patients are mapped. A patient can have several
conditions. Hypertensive heart disease WITH heart failure counts as both
hypertension and heart failure.
"""

CONDITION_MAP = {
    "hypertension": [
        "Essential (primary) hypertension",
        "Benign hypertension",
        "Hypertension",
        "Malignant hypertension",
        "Secondary hypertension, unspecified",
        "Hypertension secondary to other kidney disorders",
        "Hypertension secondary to endocrine disorders",
        "Other secondary hypertension",
        "Renovascular hypertension",
        "Hypertensive heart disease with (congestive) heart failure",
        "Hypertensive heart disease without (congestive) heart failure",
        "Hypertensive kidney disease with kidney failure",
        "Hypertensive kidney disease without kidney failure",
        "Hypertensive heart and kidney disease, unspecified",
        "Hypertensive heart and kidney disease with kidney failure",
        "Hypertensive heart and kidney disease with (congestive) heart failure",
        "Hypertensive heart and kidney disease with both (congestive) heart failure and kidney failure",
    ],
    "diabetes": [
        "Type 2 diabetes mellitus without complication",
        "Type 2 diabetes mellitus with unspecified complication",
        "Type 1 diabetes mellitus without complication",
        "Type 1 diabetes mellitus with unspecified complication",
    ],
    "dyslipidaemia": [
        "Hyperlipidaemia, unspecified",
        "Pure hypercholesterolaemia",
        "Mixed hyperlipidaemia",
        "Pure hyperglyceridaemia",
        "Other hyperlipidaemia",
        "Hyperchylomicronaemia",
        "Disorder of lipoprotein metabolism, unspecified",
    ],
    "heart_failure": [
        "Heart failure, unspecified",
        "Congestive heart failure",
        "Congestive heart failure, diastolic",
        "Congestive heart failure, systolic",
        "Congestive heart failure, combined systolic and diastolic",
        "Left ventricular failure",
        "Hypertensive heart disease with (congestive) heart failure",
        "Hypertensive heart and kidney disease with (congestive) heart failure",
        "Hypertensive heart and kidney disease with both (congestive) heart failure and kidney failure",
    ],
    "ihd_cad": [
        "Atherosclerotic heart disease, of native coronary artery",
        "Atherosclerotic heart disease, of unspecified vessel",
        "Atherosclerotic heart disease, of autologous bypass graft",
        "Atherosclerotic heart disease, of nonautologous bypass graft",
        "Atherosclerotic cardiovascular disease, so described",
        "Unstable angina",
        "Angina pectoris, unspecified",
        "Angina pectoris with documented spasm",
        "Other forms of angina pectoris",
        "Old myocardial infarction",
    ],
    "cardiomyopathy": [
        "Ischaemic cardiomyopathy",
        "Cardiomyopathy, unspecified",
        "Dilated cardiomyopathy",
        "Obstructive hypertrophic cardiomyopathy",
        "Other hypertrophic cardiomyopathy",
        "Other restrictive cardiomyopathy",
        "Other cardiomyopathies",
        "Cardiomyopathy in other diseases classified elsewhere",
        "Cardiomyopathy in metabolic diseases",
        "Cardiomyopathy due to drugs and other external agents",
        "Cardiomyopathy in the puerperium",
        "Endomyocardial (eosinophilic) disease",
    ],
    # Sensitivity-analysis variables only (leakage concerns):
    "cardiogenic_shock": [
        "Cardiogenic shock",
    ],
    "prior_revasc": [
        "Presence of aortocoronary bypass graft",
        "Presence of coronary angioplasty implant and graft",
    ],
}