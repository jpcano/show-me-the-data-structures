## Reasoning Behind Decisions:

The `find_files` function has been implemented using recursion and it explores the filesystem filetree in an depth-first fashion. For each filename found in the traversal it checks if its suffix matches the suffix provided.

## Time Efficiency:

Due to the fact that are exploring each one of the files in the filetree in an depth-first fashing it is true that for each file we are doing the following operations:

- Prefix the filename with the path prefix: $O(1)$
- Check if it is a file or directory: $O(1)$
- Check if the filename suffix matches our suffix: $O(s)$, where $s$ is the lenght of the suffix. We can assume that $s << n$, $n$ being the number of files in the filetree.
- Append the file found to our accumulative list: $O(1)$

Considering these facts we can conclude that the time complexity of `find_files` is linear:

$O(n)$

## Space Efficiency:

We are keeping track of the files found in an accumulation list. In the worst scenario, where all the files in the filetree mathces our suffix the space complexity of our function is:

$O(n)$
