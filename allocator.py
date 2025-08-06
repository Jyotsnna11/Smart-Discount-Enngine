import numpy as np
from utils import normalize

def calculate_scores(agents, weights):
    performance = normalize([a['performanceScore'] for a in agents])
    seniority = normalize([a['seniorityMonths'] for a in agents])
    targets = normalize([a['targetAchievedPercent'] for a in agents])
    clients = normalize([a['activeClients'] for a in agents])

    scores = []
    for i in range(len(agents)):
        score = (performance[i] * weights['performance'] +
                 seniority[i] * weights['seniority'] +
                 targets[i] * weights['targets'] +
                 clients[i] * weights['clients'])
        scores.append(score)
    return scores

def allocate_discounts(siteKitty, agents, weights, min_alloc=500):
    scores = calculate_scores(agents, weights)
    total_score = sum(scores)
    allocations = [(score / total_score) * siteKitty for score in scores]

    # Ensure constraints and rounding
    allocations = np.maximum(allocations, min_alloc)
    allocations = allocations / allocations.sum() * siteKitty
    allocations = np.round(allocations, -1)

    difference = siteKitty - allocations.sum()
    allocations[0] += difference

    return allocations