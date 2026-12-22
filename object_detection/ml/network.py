from tensorflow.keras import layers, models

def build_cnn(input_shape = (128,128,3)):
    model = models.Sequential([
        # Input Layer
        layers.Input(shape=input_shape),
        
        # The first hidden layer 
        # 16 is the filters, they are like a window looking for the pattels and each is 3*3 size.
        layers.Conv2D(16, (3,3), activation='relu'),
        # Max poolian layer
        layers.MaxPooling2D(),
        
        # Second hidden layer
        layers.Conv2D(32, (3,3), activation='relu'),
        # Max poolian 
        layers.MaxPooling2D(),
        
        # Third hidden layer
        layers.Conv2D(64, (3,3), activation='relu'),
        # Max Poolian
        layers.MaxPooling2D(),
        layers.Flatten(),
        
        layers.Dense(64, activation='relu'),
        
        # Output layer
        layers.Dense(1, activation='sigmoid')
    ])
    return model 
