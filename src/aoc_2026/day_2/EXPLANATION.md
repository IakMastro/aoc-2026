# Day Two

## Part 1

We have a list of linear destinations. The waypoints have a repeating pattern of six colors:

- `red (r)`
- `orange (o)`
- `yellow (y)`
- `green (g)`
- `blue (b)`
- `violet (v)`

There is a robot that follows instructions and it moves directions. We need to the distance the robot will travel.

We need to create a list of characters (or a string) and we need to loop through it.

We need to follow this loop:

1. For each character in the string
   1. Is the target here?
      1. Yes, go to the next waypoint
   2. No, add one to the distance

> [!NOTE]
> I do not think I know which one is the string of characters I should follow.
> I am kinda confused, but I think I will figure it out!

I made a wrong assumption. The problem is much simpler than what I thought!

The input is repeated, so I need to repeat the sequence until it satisfies the program!

## Part 2

The problem seems to be that I need to re-arrange the letters.

It is a lot more simpler and the solution is almost ready from yesterday's problem.

Actually, the solution was to find the repeated characters and re-arrange the letters so it will have the most optimal path!

## Conclusion

This was a really great challenge, that I was stuck for a bit, until I noticed the pattern. When I found what I had to do, and saw it implemented correctly, I had an epiphany that I had not felt in a short while, to be honest!

Today's album was Dream Theater's Six Degrees of Inner Turbulence!
