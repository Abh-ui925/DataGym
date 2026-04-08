## DataGym: An OpenEnv Environment for Data Cleaning Optimization
Overview

DataGym is a simulation environment designed to evaluate and train AI agents on data cleaning and preprocessing tasks. The environment models real-world data engineering workflows, where actions must be applied sequentially and involve trade-offs.

Unlike static pipelines, DataGym requires agents to make decisions step-by-step, where each action impacts the dataset and influences future outcomes.

## Problem Statement

In real-world machine learning systems, data preprocessing is not a one-step operation. It involves:

Handling missing values, duplicates, and outliers
Choosing appropriate transformations
Balancing data quality against information loss

DataGym provides a structured environment to simulate these challenges and evaluate decision-making strategies.

## 🧠 Key Features

* Step-based environment (`step()`, `reset()`, `state()`)
* Structured Observation, Action, Reward models
* Multi-step decision-making with irreversible effects
* Reward shaping based on accuracy, data loss, and efficiency
* 3 difficulty levels (easy → medium → hard)
* Deterministic + stochastic behavior (noise injection)

## System Design

The environment follows a standard step-based interaction model:

reset() initializes the environment
step(action) applies an action and updates the state
state() returns the current dataset summary

Each step modifies the dataset and produces a reward based on the effectiveness of the action.

## Observation Space

The agent does not see raw data but instead receives a summarized representation:

missing_values (float): proportion of missing values
duplicates (float): duplicate ratio
outliers (float): proportion of outliers
num_features (int): number of features
correlation_score (float): feature relevance metric
accuracy (float): current model performance



## 🎮 Action Space

* drop_missing
* fill_missing_mean
* remove_duplicates
* normalize
* remove_outliers
* drop_low_corr_features
* encode_categorical
* do_nothing



## Reward Function

The reward function is designed to guide the agent toward optimal strategies:

Positive reward for improving model accuracy
Penalty for unnecessary data removal (data loss)
Penalty for excessive or redundant cleaning steps
Penalty for actions that reduce performance

This ensures the agent learns efficient, goal-oriented behavior rather than applying all possible transformations.

## 🎯 Tasks

### 🟢 Easy

Low-noise dataset with minor issues

### 🟡 Medium

Moderate corruption requiring correct sequence

### 🔴 Hard

Highly noisy dataset with misleading signals and stochastic behavior


## Evaluation

Tasks are evaluated using a grading system that measures:

Accuracy improvement
Efficiency of actions
Ability to avoid unnecessary operations

Each task produces a score between 0.0 and 1.0.

## ⚙️ Setup

```bash
pip install -r requirements.txt
pip install -e .
```

Run validation:

```bash
openenv validate
```


## 🤖 Baseline Inference

```bash
python inference.py
```



## 🐳 Deployment

```bash
docker build -t data-gym .
docker run -p 7860:7860 data-gym
```
## API Endpoints
GET /reset
Initializes the environment
POST /step
Applies an action and returns updated state
GET /eval
Evaluates all tasks
GET /eval/{difficulty}
Evaluates tasks by difficulty (easy, medium, hard)

## 📌 Motivation

Real-world data pipelines are iterative and require trade-offs. DataGym provides a structured benchmark to evaluate AI agents on realistic preprocessing challenges.



## 🏁 Conclusion

DataGym demonstrates how sequential decision-making, reward shaping, and structured evaluation can be applied to a practical problem in machine learning pipelines. It serves as a platform for developing and testing intelligent data preprocessing agents.
