is a systemthat uses AI to predict future repairs and full costs of a single car in current situation, how it can be minimized and a set of tecniques to propagate this alghoritms on a set of cars. + уменьшить простой тк мб стоимость авто не так важно как длительность и стоимость простоя авто; количество инцидентов неплановый-плановый
кол-во внеплановых инцидентов.

Primary AI model is a decision tree, since it is whitebox - user of the service can see why sucha result is calculated and how it can be changed.
Provides services:
- Prediction of future costs fo the repair of the selected car(s)
- Prediction

In general AI training contains:
- Initiate data:
    - Load parameters
    - Pull all tables
    (it means that all parameters provided after are not links to some other info, normally it increases total amount of parameters since 1 link may contain a lot of "raw" parameters; Example: all models' names of the cars will be converted to parameters of this auto model.)
- Preprocess parameters:
    - Manual preprocessing
    (clean known backgrounds that will cause problem for AI training (like inflation in prices). Connected to meaning of the parameter, so can not be mathematically detected nor "cleaned"; maybe not required since those changed like inflation do not stop with time so it is more logical)
    
    - Divide text-like parameters from non-text-like parameters
    - Make tokenizers for text-like parameters
    (Strings can not be directly processed, they must be converted to numbers/vectors first. That is what tokenizers do.)

    - Divide in train/test/valid
- Choose and train AI:
    - Optimizing inputs of the primary AI model TODO:[through Stacking?]
    - Train models
    - Optimize hyperparameters


[]detecting non-text-like params
[]BPE
[]

[]usage of test
[]usage of valid



to 09.02.2026 Basic program: only BPE for string parameters and only train/test random forest, predicting [dates and descriptions] of unscheduled repairs
to 10.02.2026 optuna hyperparameters, change to train/test/valid
to 13.02.2026 Finish debugging basic program
to 15.02.2026 Predicting other important params
to 17.02.2026 Try PolynomialFeatures
to 19.02.2026 Try Stacking/Blending
to 25.02.2026 Predicting other important params

