# AI Jaccard Similarity Analysis — Day 9 PM (Part D)

---

## 1. Exact Prompt Used

> "Write a Python function that calculates the Jaccard similarity between two sets of strings. Explain what Jaccard similarity is and where it is used in industry."

---

## 2. AI-Generated Output (pasted verbatim)

```python
def jaccard_similarity(set_a: set, set_b: set) -> float:
    """
    Calculate the Jaccard similarity between two sets.

    Jaccard similarity = |A ∩ B| / |A ∪ B|

    Returns a float between 0.0 (no overlap) and 1.0 (identical sets).
    Returns 0.0 if both sets are empty.
    """
    if not set_a and not set_b:
        return 0.0
    intersection = set_a & set_b
    union        = set_a | set_b
    return len(intersection) / len(union)
```

> **What is Jaccard similarity?**  
> Jaccard similarity (also called Jaccard index) measures how similar two sets are. It is the ratio of the size of their intersection to the size of their union. A value of 1.0 means the sets are identical; 0.0 means they share no elements.

---

## 3. Testing the AI Output

```python
set_a = {'python', 'java', 'sql'}
set_b = {'python', 'sql', 'docker', 'aws'}

score = jaccard_similarity(set_a, set_b)
print(score)
# Intersection: {'python', 'sql'} → size 2
# Union: {'python','java','sql','docker','aws'} → size 5
# Jaccard = 2/5 = 0.4  ✅
```

### Formula Verification

| Step | Value |
|------|-------|
| A ∩ B | `{'python', 'sql'}` → size **2** |
| A ∪ B | `{'python','java','sql','docker','aws'}` → size **5** |
| Jaccard | 2 / 5 = **0.4** ✅ |

**The formula is correct.**

### Edge Case Analysis

| Input | Expected | AI handles? |
|-------|----------|-------------|
| Both empty sets | `0.0` | ✅ explicit guard |
| One empty set | `0.0` (union = other set, intersection = ∅) | ✅ maths works naturally |
| Identical sets | `1.0` | ✅ intersection == union |
| Completely disjoint | `0.0` | ✅ |

**Verdict: The AI output is correct and handles all edge cases properly.** No changes needed to the logic — only optional improvements like type hints and a one-sided empty guard (already included).

---

## 4. Where Jaccard Similarity Is Used in Industry

Jaccard similarity is a widely-used metric in multiple domains. In **recommendation systems** (e.g. Amazon, Spotify), it helps find users with similar purchase or listening histories by comparing the sets of items they've interacted with, enabling collaborative filtering. In **Natural Language Processing**, it is used to compare documents or sentences by treating each as a bag of words (or n-gram tokens), making it useful for near-duplicate detection and document clustering. **Plagiarism detection tools** such as Turnitin use Jaccard (or Jaccard-derived measures like MinHash) to identify overlapping passages between submissions and a reference corpus at scale. Finally, in **bioinformatics**, it is applied to compare gene-expression profiles or genomic feature sets, where the elements of each set represent observed biological markers rather than words or products.
