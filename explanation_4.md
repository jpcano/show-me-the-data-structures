
## Reasoning Behind Decisions:

A simple stack-based depth first search algorithm was used to search the specific user_id in the filesystem tree.

## Time Efficiency:

We can see that in the worst case the search algorithm will have to visit each file on each one of the groups and therefore the time complexity will be:

$O(F)$, where $F$ is the total number of files across all the groups/nested groups.

## Space Efficiency:

Since we are doing a depth first search, we need to store the non visited groups on each level and therefor the worst sceneary space-wise will be linear:

$O(G)$, where $G$ is the total number of groups.