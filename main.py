import pandas as pd
from datasets import Dataset

from sklearn import tree

from tokenizers import Tokenizer, trainers
from tokenizers.models import BPE
# from tokenizers.trainers import BpeTrainer
from tokenizers.pre_tokenizers import Whitespace

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
# import optuna




DATABASE_PATH="ПримерДанныхБазы.xls"
TARGETS=['target_str','target_int']

TRAIN_TEST_VALID_PERCENTAGES=(.9,.1) # percentages can be selected with optuna; currently just train-test

OPTUNA_N_TRIALS=32
seed=42

IS_DEBUG_DATABASE:bool=True

#= check manual vars
if sum(TRAIN_TEST_VALID_PERCENTAGES)!=1:raise ArithmeticError("Sum of TRAIN_TEST_VALID_PERCENTAGES is not 1")







#====== Load parameters
data_raw=pd.read_excel(DATABASE_PATH) # TODO: RAM hit, so must NOT be done with xls directly: datasets.load_dataset(file=DATABASE_PATH, streaming=True),, xls долго открывается, так что при load нужно будет одновременно нейронка тренится и xls открывается частично

# convreting to huggingface database (as it should have been)
data_raw = Dataset.from_pandas(data_raw, preserve_index=False)
'''
d = Dataset.from_dict({
    "A": ["a", "b"], 
    "B": ["c", "d"], 
    "target_str": ["e", "f"], 
    "target_int": [0, 1]
})
'''
data_raw = Dataset.from_dict({
    "A": ["a", "b"], 
    "B": ["c", "d"], 
    "target_str": ["e", "f"], 
    "target_int": [0, 1]
})

#====== Pull all tables TODO



#====== Preprocess parameters TODO
data_preprocessed=data_raw

#====== Divide text-like parameters from non-text-like parameters

def tokenize(data_to_tokenize):# returns tokeniser
    # There is 2 types of tokenizers: simple and BPE. Simple means that given parameter as a single categorical feature, BPE allows to search tags and structures in given str for better AI feature sensation
    # Since skikit trees can not do anything with strings but compare them they already use strings as sincle categorical feaure (either parameter==A or !=A, there is [no parmaeter in A] etc.), so "tokenizer" return string itself to elliminate features and make training of AI faster
    # If parameter has enough variety and can be used with BPE effectively it will be applied.





    #after this line BPE is generated

    tokenizer = Tokenizer(BPE())
    tokenizer.pre_tokenizer = Whitespace()

    trainer = trainers.BpeTrainer(
        vocab_size=30_000,
        # min_frequency=2,            # ignore tokens that appear < 2 times => info dissapears
    )


    def BatchIterator(batch_size=1024):
        for i, sample in enumerate(data_to_tokenize):
            if i >= batch_size:
                break
            yield sample
        

    tokenizer.train_from_iterator(BatchIterator(), trainer)

    return tokenizer


tokenizer_lib={} #{"parameter name":tokenizer(),...}; If parameter is not in list it requires no tokenizer; tokenizers are saved for a)detokenizing targets;b)debugging
for parameter_name in data_preprocessed.features:
    if not data_raw.features[parameter_name].dtype in ("string", "large_string"):continue #check if type is string

    #TODO:check if type MUST be string, so there is at least 1 paramaeter that can not be converted to float:
    # [s.strip().lstrip('-+').replace('.','').replace('e','').replace('E','').isdigit() for s in data_preprocessed.]:#Firstly selecting random small amonunt of samples since checking all samples will waste time

    # tokenize parmeters
    curr_tokenizer=tokenize(data_preprocessed[parameter_name])
    print(parameter_name,data_preprocessed[parameter_name])
    tokenizer_lib[parameter_name]=curr_tokenizer
    
    def tokenize_function(example, param_name):
        processed_value = curr_tokenizer.encode(example[param_name]).ids
        return {param_name: processed_value}
    
    data_preprocessed.map(tokenize_function,fn_kwargs={"param_name":parameter_name},batched=True)



#====== Optimizing inputs of the primary AI model TODO:[through Stacking?]



#====== Train main model (TODO: optimize hyperparameters)
#WARN for k-fold like train/test: all of train data must be before all of the test data.

#divide train/test/validation and features/targets

train_and_test=data_tokenized.train_test_split(
    test=TRAIN_TEST_VALID_PERCENTAGES[1],
    seed=seed)

split_xy = lambda ds: ds.remove_columns(TARGETS), ds.select_columns(TARGETS)
X_train, y_train = split_xy(train_and_test['train'])
X_test, y_test = split_xy(train_and_test['test'])




model=RandomForestRegressor(max_depth=32,random_state=seed)
model.fit(X_train,y_train)

print(mean_squared_error(model(X_test),y_test))


#=== OPTUNA (TODO)
# def objective(trial):
#     #  classifier_name = trial.suggest_categorical("AI_type",[])

#     max_depth=trial.suggest_int('max_depth',8,64,log=True)
#     model=tree.DecisionTreeRegressor(
#         max_depth
#     )
#     model=model.fit(data)


#     return full_costs #TODO: [calculating costs] must be included?

# study=optuna.create_study()
# study.optimize(objective,
#     n_trials=OPTUNA_N_TRIALS
# )