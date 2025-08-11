# From the folder that contains Environmental_Finance_Thesis/
git init
git add .
git commit -m "chore: bootstrap environmental finance thesis starter"
git branch -M main
git remote add origin https://github.com/mrjjinbbang/thesisidea.git
git push -u origin main

# Create develop for ongoing work
git checkout -b develop
git push -u origin develop
