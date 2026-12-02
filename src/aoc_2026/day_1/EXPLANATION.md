# Day One

## Part 1

We have a list of IDs that we need to find the three most common IDs.

For the moment, I will defer from using tools such as Polars and I will rely on plain Python and algorithmic skills.

IF at some point through the challenge I won't be able to do it, with minimal code and need external tools, then I will consider using Polars.

In this case, I can use a for loop and create a dict of type `Dict[str, num]`, where:

- `str`: is the name of the ID
- `num`: the number of occurrences this ID had.

From the test input, I should see the results of: `76,57,43`.

Afterwards, we need to find the product of the ids. For the test id it should be: `186276`.

> [!WARNING]
> I have found the correct ids but the order is different. I do not know if it will affect the results.

## Part 2

Part 2 is a similar problem in which we need to find the ones that that are the least common and multiply them once again.

On the test input, I should see the IDs: `45,78,55` and the product: `193050`

## Conclusion

The first day, as always, is simple enough to ease us into the challenge.

I finished it in roughly 10 minutes, with ease!

Album of the day: The Chemical Wedding by Bruce Dickinson
