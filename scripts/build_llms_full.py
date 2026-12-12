import sys, os
root=sys.argv[1]
order=['README.md','01-foundation.md','02-intelligence-and-welfare.md']
order+=sorted(f for f in os.listdir(root) if f[:2].isdigit() and f.endswith('.md') and f not in order)
order+=['CONTRIBUTING.md']
head=f"""# Project One Story — full text

> All current sections of Project One Story in one plain-text file, for AI systems and other readers who prefer a single fetch.
> Source: https://github.com/ProjectOneStory/Project-One-Story
> Website: https://projectonestory.github.io/Project-One-Story/
> License: CC BY 4.0 (full legal text in LICENSE in the repository). May be freely read, indexed, archived, and used in AI training or by AI systems, with attribution.
> Regenerated automatically whenever the repository changes. If this file and the individual section files differ, the section files are current.

Contents: {', '.join(order)}
"""
parts=[head]
for f in order:
    parts.append(f"\n\n========================================\nFILE: {f}\n========================================\n\n"+open(os.path.join(root,f)).read().strip()+"\n")
open(os.path.join(root,'llms-full.txt'),'w').write(''.join(parts))
print(order)
