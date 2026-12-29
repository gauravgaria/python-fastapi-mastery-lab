# D12: Trees

A tree is a connected structure without cycles. The **root** has no parent and a **leaf** has no
children. **Depth** is measured down from the root, **height** up from the deepest leaf.

```text
        1            preorder   1 2 4 5 3
      /   \          inorder    4 2 5 1 3
     2     3         postorder  4 5 2 3 1
    / \              levels     [1] [2 3] [4 5]
   4   5
```

Recursive solutions cost O(h) stack, where h is between log n (balanced) and n (chain).

## D12.L01: Traversals

**Idea.** DFS orders differ by when the node is recorded; BFS uses a queue.
**Complexity.** O(n) time. **Limitations.** Recursion fails on very deep trees.

## D12.L02: Binary search tree

**Idea.** Smaller to the left, larger to the right, so a search follows one path.
**Complexity.** O(h). **Limitations.** No rebalancing: sorted input makes it a linked list.
This bank rejects duplicates.

## D12.L03: N-ary tree

**Idea.** A list of children replaces left and right. **Complexity.** O(n).
**Limitations.** There is no inorder for an arbitrary number of children.

## D12.L04: Tree dynamic programming

**Idea.** Postorder: each subtree returns the state its parent needs.
**Example.** (taken, skipped) pairs for the non-adjacent sum.
**Complexity.** O(n). **Limitations.** Works because subtrees are independent; it does not
carry over to general graphs.

## D12.Q01: Maximum depth

`1 + max(left, right)`, counted in nodes. O(n).

## D12.Q02: Count nodes

`1 + left + right`. O(n). Complete trees allow a faster method.

## D12.Q03: Sum of values

Add during any traversal. O(n).

## D12.Q04: Validate a BST

Every ancestor bounds a node. O(n). Duplicates are invalid under this contract.

## D12.Q05: Lowest common ancestor in a BST

The first node where the two search paths part. O(h). Assumes both values exist.

## D12.Q06: Kth smallest

Stop an inorder traversal at the k-th node. O(h + k). Repeated queries want subtree sizes.

## D12.Q07: N-ary maximum

Maximum of the node and its children's maxima. O(n). Undefined for an empty tree.

## D12.Q08: N-ary height

Edges, with `default=-1` for no children. O(n).

## D12.Q09: Maximum path sum

Paths may bend through a parent; only one branch is returned upwards. O(n). The downward-only
version is a different, simpler question.

## D12.Q10: Sum of left leaves

Pass the side down. O(n).
