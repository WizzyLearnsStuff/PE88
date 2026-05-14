# Input k -> Output The Value for which a sequence of k length of same sum and product can exist

# Note
# No need to find an actual sequence

# Minimal Product is all 1
# 0 can't be a part of the sequence (can't be first and always sum != product)
# minimal sum possible is all 1's too

# Sm Minimal Product MP = 1 for any k
# Minimal Sum MS = k for any k

# now we need to enforce MS = MP = N and we need to find N for any k
# lemma 1
# N >= k
# since MS = k atleast hence N>=k for any k

# Note
# every Item which is not 1, adds value to the sum and product

# a b => a + b = a * b
# assume 11 => 2 = 1
# 12 > 3 = 2
# 22 > 4 = 4
# now 3
# 111 > 3 = 1
# 112 > 4 = 2 (+1 for sum)
# 113, 122 +2
# 114, 123, 222 +3 > 123 has matching so the answer k + 3

# lets say the minimal answer is k + x

# lemma 4
# the answer cant be prime, lemma 3
# and K >= 2 if answer was prime then the repsentation has that prime and all 1
# but then the sum exceeds the product


# Assume the answer is k
# add x
# write down the various sum sequences to x
# add 1 to that sum sequnce under lenght min(k, x) and compute product
# (1 + a) (1 + b) (1 + c) ... = k + x
# a + b + c + ... = x
# k + a + b ... = 1 + a + b + ab + c + ac + abc + ...
# k = 1 + ab + ac + abc + ...
# if the sequence length was l
# then there are 2^l - l non zero terms on RHS
# l<=k (lenght of sequence is at max k)
# k >= 2^l - l (minimal bound on that sum)
# k + l >= 2^l
# l <= log2(k + l) <= log2(k) + 1
# l <= log2(k) + 1
# so log2k + 1 max items are non-one due to algebra itself


# Also the is always less than or eq 2 * k, since 2*k is an answer but not always minimal
# The has to be atleast k + 1, and at most 2 * k

#start from l = 1
# a + 1 = k + x
# x = a
#> k = 1 > x = 0 is minimal already, ignore l = 1
# answer is hence atleast k + 2

# l = 2
# (1 + a)(1+b) = k + x
# a + b = x
# 1 + x + ab = k + x
# 1 + ab = k
# ab = k - 1
# a is always smaller, the solution possible without knowing k - 1 is
# a = 1, b = k - 1
# if b has divisors
# then a takes on those divisors and b gets divided to find minimal x
# which is around when a = b
# say k-1 is a perfect square, k = 5
# a = 1, b = 4
# a = 2, b = 2, 3 * 3 = 9 -> this is the minimal solution by touching two items
# a shorter one exist in the third dimension

# l = 3
# 1 + a + b + ab + c + ac + bc + abc = k + x
# 1 + ab + bc + ca + abc = k
# ab + bc + ca + abc = k - 1
# this needs to be solved while minimising a + b + c
# a, b, c, 3c2, 3c3

# 2^l - l - 1 different terms that gives a stopping condition too


# Okay so
# iterate over k
# change values of x while increasing -> Max uptil k
# For every x explore all sequences of all lengths possible -> max length is log2(k) + 1
# x >= 2, l>=2 obviously
# l <= x and 2 ^ l - l - 1 <= k - 1 these two conditions
# so we loop for l = 2 about x / 2 times since ordered pairs
# for l = 3 c = x - i, i >= 2 and i goes up till floor(x / 2) right, since c must be greatest
# then for every i we have i / 2 pairs -> 1/2 * sum till x / 2 => (x * (x+2))/(2^3) - O(1)
# for l = 4, d =  x - i, i >= 3, i<=floor(x / 2)
# for every i, (i * (i + 2)) / 2^3 triples summed over i => (1/8 * sum of i^2 + 2 * i till x/2) - O(x)
# (1/(2^5 * 3!) * x * (x+2) * (x + 1)) - O(x^2)
# for l = 5, sum of i^3 adds a 4 and 2^4 to denomination is as O(x^4) with bounded cubed deviation
# 3, 5, 9, 2l - 3 is the obvious predictor for power of 2
# as l increases x^(l-1)/(2^(2l-2) * 2 * (l-1)!) -> l is less than x remember always
# so each term as (x/4 * 1/l-1)^(l-1) is an underestimate
# the GP sum (x^2 + ... + x^(l-1))* 1/4^(l-1) is a overestimate
# (x^2)(x^(l-2) - 1)/(x - 1) * 1/4^(l-1) -> This is O(x^(l-1)) where l is max length
# x can keep increasing, l <= log2(k) + 1
# O(x^(log2(k))) -> O(k^log2(x)) (behaves faster than O(kx) basically lets take the undestimate)
#
#
# Now x increases from x=2 till x = k
# That basically yields O(k^3)
# So for all k we get O(k^4)
# 12000 is around, 1.2 * 10^4 -> 10^17 ish steps, cpu does 10^9 steps
# 10^8 seconds
# obviously too long
# hmmmm...
# unless a tighter bound is O(x^(l-2)) then it is overall like O(k^3)
# 10^4 seconds
# or if its even lower
# Idk the complexity lol
# but not feasible


# Substructure Approach
# f(k) = N = k + x
# g(k, x) = 1 or 0 -> 1 if a set exists, 0 if not
# h(k, [x]) = the set of integers for achieving k + [x] minimal set if x is missing
# Based on past information can we find new answers?
# k + 1, sum is up by 1 and product is same
# 1, a1, a2, a3... ak
# if we know h(k, x + 1) do we know h(k + 1, x)?? Unlikely since x + 1 maybe prime anyway
# so this relation is gone

# what about 2k
# sum is up by k product is same

# for k + 1
# new item is added
# i is the new item
# now for k does adding i and multiplying by i preserve it?
# i * N = i + N => (i - 1) * N = i
# N = i/(i - 1)
# huh,N is an integer
# i-1 divides i
# i = 2, N=2 nosensical stuff
# relation k + 1 is invalid

# let me define
# b(k, [N]) = h(k, [N-k])

# b(k - 1, N / ak) doesn't work

from collections import namedtuple
from functools import reduce
from math import ceil, sqrt
from operator import mul


def get_partitions(remaining_sum: int, length: int, prefix = ()):
    # Base case: if length is 1, the last part must be the remaining sum
    if length == 1:
        if remaining_sum >= (prefix[-1] if prefix else 1):
            yield prefix + (remaining_sum,)
        return

    # Determine lower limit to ensure non-decreasing order (unordered)
    lower_limit = prefix[-1] if prefix else 1

    # Iterate through possible values for the current step
    for val in range(lower_limit, remaining_sum // length + 1):
        yield from get_partitions(remaining_sum - val, length - 1, prefix + (val,))

# for k in range(2, 1000):
#     minx = -1
#     for x in range(2, k + 1):
#         l = 2
#         while l <= x and (2 ** l - l - 1) <= (k - 1):
#             for seq in get_partitions(x, l):
#                 if x + k == reduce(mul, map(lambda p: p + 1, seq), 1):
#                     minx = x
#                     print(k, k + x, minx, seq)
#                     break
#             l += 1
#             if minx != -1:
#                 break
#         if minx != -1:
#             break
# obviously not gonna be optimal

# okay so obviously partitioning in additive space is stupid

# x = N - k gets partitioned over max k slots,
# which superpolynomial in k and x :(

# Now N gets factorised

# sieve
L = 25000
m = L
p = [2]
l = [True] * (m // 2) # 0-3,1-5,2-7
for i in range(m // 2):
    k = i * 2 + 3
    if l[i]:
        for k2 in range(k * 3, m + 3, k * 2):
            l[(k2 - 3) // 2] = False
        p.append(k)

ps = set(p)
c = len(p)
def primef(x):
    f = []
    i = 0
    while i < c and p[i] * p[i] <= x:
        cnt = 0
        while x > 1 and x % p[i] == 0:
            x = x // p[i]
            cnt += 1

        if cnt:
            f.append((p[i], cnt))

        i += 1
    return f + [(x, 1)] * (x != 1)

# print(len(p), p)

# Ok now
# Generate all possible unordered factorisations
# can check if those factorisations have the sum prop wrt k

# also to note
# case 1 - prime number -> we know the answer is not prime :/
# case 2 - composite -> find factorisations

# now we have factorisations for each
# sum
# find x - sum + len(factorisation), store as ck
# iff x gt sum
# set k[ck] = min(k[ck], x)

# Do this for numbers till 24000

# Okay so how do I generate those factorisation sequnces
# it helps to think of them as partitiions of a list
# 2^3, 5^2, 7^4 -> 2,2,2,5,5,7,7,7,7
# 9 items
# {2},{2},...{7} set of 9 singletons is one partitioning
# 8 items
# but the factorisation with {2,2} shows up once only
# I start of with a reccurence for this
# A prefix partition and left over
# #{2, 2} => {{2}, {2}}, {{2, 2}}
# #{2, 2, 2} => {{2}, #{2, 2}}, {{2, 2, 2}} => {{2}, {2}, {2}}, {{2}, {2, 2}}, {{2, 2, 2}}
# #{2, 2, 2, 2} => {{2}, #{2, 2, 2}}, {{2, 2}, #{2, 2}} {{2, 2, 2, 2}}
# This recurrence got duplicates did you notice {{2, 2}, {2}, {2}}?

# I am gonna DFS my way over numbers by the prime factorisation
# and while doing that I will so construct all possible factorisations
# by knowing n and fact on n I will add prime p to the factorisation

def multprime(seq: list[int], p):
    for i in range(0, len(seq) - 1):
        if seq[i] == seq[i+1]: continue
        cp = seq[:]
        cp[i] *= p
        cp.sort()
        yield cp

    if not seq: return

    cp = seq[:]
    cp[-1] *= p
    yield cp

def addprime(facts: list[list[int]], p: int):
    for seq in facts:
        # 2 cases
        # 1 add p and sort
        _l = (seq + [p])
        _l.sort()
        yield _l

        # multiply one of the unique divisors by prime p
        yield from multprime(seq, p)

L=12000
km = [L*999,] * (L+1)
kc = len(km)

Num = namedtuple('Num', ["val", "nextidx", "fact"])
st = [Num(1, 0, [[]])]
LIM = 2*L

while st:
    top = st[-1]
    prime = p[top.nextidx]

    new = top.val * prime

    if new > LIM:
        st.pop()
        continue

    # if new & 0b100010001001:
    #     print(top.val, new, list(map(lambda d: (d.val, d.nextidx), st)))

    st[-1] = top._replace(nextidx=top.nextidx + 1)

    facts = []

    # now its time to generate the factorisation as well as process them
    for seq in addprime(top.fact, prime):
        s = sum(seq)
        if s <= new:
            # number of integers used
            ck = new - s + len(seq)
            if ck < kc: km[ck] = min(new, km[ck])

        facts.append(seq)

    st.append(Num(new, top.nextidx, facts))

print(sum(set(km[2:])))
