# Final Results: Pre-trained Image Classifier for Dog Breeds

## Results Table (40 images: 30 dogs, 10 non-dogs)

| CNN Model | % Match | % Correct Dogs | % Correct NOT-Dogs | % Correct Breed | Runtime |
|-----------|---------|----------------|--------------------|-----------------|---------|
| ResNet    | 82.50   | 100.00         | 90.00              | 90.00           | [from file] |
| AlexNet   | 75.00   | 100.00         | 100.00             | 80.00           | [from file] |
| VGG       | 87.50   | 100.00         | 100.00             | 93.33           | [from file] |

## Comparison: check_images.py vs. run_models_batch.sh
The results from running check_images.py manually for each architecture matched
the outputs piped into resnet_pet-images.txt, alexnet_pet-images.txt, and
vgg_pet-images.txt by run_models_batch.sh. This is expected: the batch script
runs the same program with the same arguments. Only runtimes varied slightly
between runs.

## Objective 1: Identifying dogs vs. not-dogs
VGG and AlexNet classified all 40 images correctly (100% dogs, 100% not-dogs).
ResNet identified all 30 dogs (100%) but only 90% of not-dogs, misclassifying
cat_01.jpg as a "norwegian elkhound, elkhound".

## Objective 2: Classifying dog breeds
VGG performed best at 93.3% (28/30), mislabeling only a beagle as a walker hound
and a great pyrenees as a kuvasz. ResNet achieved 90% (27/30); AlexNet 80% (24/30).

## Objective 3: Best model architecture
VGG is the best model: the only architecture with 100% dog/not-dog accuracy AND
the highest breed accuracy (93.3%). ResNet classified breeds better than AlexNet
(90% vs 80%) but failed objective 1; AlexNet matched VGG on objective 1 but was
weakest on breeds.

## Objective 4: Time resources / "good enough" alternative
VGG was the slowest (~29s) vs ResNet (~2s) and AlexNet (~1s). If runtime were
critical, AlexNet is a "good enough" alternative: ~29x faster than VGG with
identical 100% dog/not-dog detection, sacrificing only breed accuracy
(80% vs 93.3%). ResNet is fast with better breed accuracy (90%), but its false
positive (cat classified as dog) breaks objective 1, making AlexNet the safer
fast option. Where ~30 seconds is acceptable, VGG remains the best choice.