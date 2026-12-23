# Adaline ( Adaptive Lineral Neuron)
## змінюємо ваги на основі всього набору данних

![](ML with Scikit-Learn Keras&Tensorflow/img/adaline_en.png)
### Adaline or Vidroy-Hof 
- weight change by activation func

### (o(z))
- (o(z)) = z.

### MSE (Mean Squared Error)
- Середня Квадратична Помилка (показує наскільки всередньому модель помиляється)
- MSE = (1/n) * Σ (yᵢ − ŷᵢ)²
- Приклад на 4 квітках:

| квітка     | справжній y | ŷ моделі | помилка y − ŷ | квадрат |
|------------|-------------|----------|---------------|---------|
| setosa     | −1          | −0.8     | −0.2          | 0.04    |
| setosa     | −1          | 0.5      | −1.5          | 2.25    |
| versicolor | +1          | 0.9      | 0.1           | 0.01    |
| versicolor | +1          | −0.3     | 1.3           | 1.69    |

**MSE** = (0.04 + 2.25 + 0.01 + 1.69) / 4 = 0.9975

### Threshold function

### Gradient 
- vector which show directions of the faster growth


### Gradient Descent
- method find minimum in func