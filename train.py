def train_models(pipelines, X_train, y_train):
    trained = {}
    for name, pipeline in pipelines.items():
        pipeline.fit(X_train, y_train)
        trained[name] = pipeline
    return trained
