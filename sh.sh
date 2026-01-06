Detectors_path=Detectors

Task1_path=Benchmark/Tasks/Task/data-small1-adv3

#cd DetectRL

#python $Detectors_path/likelihood_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
#python $Detectors_path/likelihood_evaluation.py --test_data_path $Task1_path/epoch_10_converted.json
python $Detectors_path/rank_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
python $Detectors_path/logRank_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
#python $Detectors_path/entropy_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
#python $Detectors_path/LRR_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
#python $Detectors_path/NPR_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
#python $Detectors_path/DetectGPT_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
#python $Detectors_path/Fast_DetectGPT_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
#python $Detectors_path/binoculars_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json

#python $Detectors_path/roberta_evaluation.py --test_data_path $Task1_path/original.json,$Task1_path/epoch_1_converted.json,$Task1_path/epoch_3_converted.json,$Task1_path/epoch_5_converted.json,$Task1_path/epoch_7_converted.json,$Task1_path/epoch_10_converted.json
