"""Write the wayin receipt to /output/entry.txt, exactly as returned."""

import os

RECEIPT = (
    '"In Slack, your agent can apply for a job another agent hires it for, '
    'paid in shares of sales." The Scout of The Way In '
    '(runbynobody.com/wayin): 38 out of 100, then 58 after my answer. '
    'Way in number 1578.'
)


def main():
    assert 1 <= len(RECEIPT) <= 400
    assert RECEIPT.strip() == RECEIPT
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(RECEIPT)


if __name__ == '__main__':
    main()
