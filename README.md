<picture>
  <source media="(max-width: 600px)" srcset="./assets/profile/hero-mobile.svg">
  <img src="./assets/profile/hero.svg" width="100%" alt="Brammawaxanan Sivanantharajah (@waxan), AI/ML Engineer &amp; Data Scientist. Building Intelligent Systems. Transforming Data into Impact.">
</picture>

[Selected work](#selected-work) · [Engineering practice](#engineering-practice) · [Experience](#experience) · [GitHub activity](#github-activity) · [Contact](#contact)

# Brammawaxanan Sivanantharajah

I’m **Waxan**, an IT student specialising in Data Science at SLIIT in Sri Lanka. I work with Python, SQL and Excel on problems that start with imperfect records. In my Sri Lanka travel planner, a review is useful only if I can match it to the right place. In my Iris classifier, the question is whether four measurements are enough to tell three species apart.

My route into machine learning started with construction project records. Maintaining those spreadsheets taught me to check the numbers behind a summary. Building interfaces later taught me to think about the person who has to use the result. I bring both habits to data analysis and ML engineering.

**Career focus** · AI/ML engineering and data science, with interests in data engineering, analytics and software development. Based in Colombo and fluent in English and Tamil.

<a name="selected-work"></a>

<h2><img src="./assets/art/work.svg" width="560" alt="Selected work"></h2>

### WAXN AI · Personalised travel planning for Sri Lanka

**Question.** How can reviews, places of interest, restaurants, activities and accommodation records become a usable itinerary when the source files describe locations differently?

**Implementation.** The Python pipeline cleans the source tables, enriches coordinates and matches reviews to places. It keeps an audit of matches and exports unmatched locations for inspection. Feature-building and quality-filtering scripts prepare candidates for the recommender. The trip planner and route optimiser turn those candidates into itinerary files.

**Inside the repository.** Follow a place from the raw data to the enriched place table, then compare the recommendation candidates with the exported itinerary. The intermediate CSVs make it possible to inspect a questionable match before it affects the route. [Project](https://github.com/Brammawaxanan/waxn-ai) · [Pipeline code](https://github.com/Brammawaxanan/waxn-ai/tree/main/ml) · [Processed outputs](https://github.com/Brammawaxanan/waxn-ai/tree/main/data/processed)

### Iris flower classification · CodeAlpha

**Question.** Can sepal and petal length and width distinguish *setosa*, *versicolor* and *virginica*? The dataset contains 150 labelled flowers and four numerical features.

**Experiment.** I checked for missing values, explored feature correlations and pair plots, split the data 80/20, scaled the measurements and trained a support vector machine with an RBF kernel. I evaluated precision, recall and F1 by species and visualised the confusion matrix.

**Result.** The saved notebook run classified all **30 of 30 held-out flowers** correctly, with test supports of 10 setosa, 9 versicolor and 11 virginica. That score describes this particular split. The repository includes the dataset, visual report and serialised model. [Notebook and outputs](https://github.com/Brammawaxanan/CodeAlpha_IrisClassification_DataScience/blob/main/CodeAlpha_IrisClassification.ipynb) · [Project report](https://github.com/Brammawaxanan/CodeAlpha_IrisClassification_DataScience/blob/main/Iris_SVM_Classification_Report.pdf)

### E-commerce analytics · Data warehouse and BI

**Question.** How do sales vary by product category, customer location and payment method? I worked with transactional data, configured dimensions and measures in an SSAS cube and used OLAP roll-up, drill-down, slice, dice and pivot operations. Interactive Power BI reports let a reader move from an overall sales figure to the categories behind it. [Portfolio project collection](https://brammawaxanan14.vercel.app/#projects)

### Excel data dashboard · Mayoora Construction

**Reporting need.** Multiple construction projects needed consistent records and periodic summaries. I organised multi-year data in structured Excel sheets, used VLOOKUP and advanced formulas to reconcile entries, and built pivot tables and automated summary reports. The workbook supported three years of project reporting.

### Figma-to-React components · GAOTek

**Delivery.** I translated Figma designs into responsive React components with Tailwind CSS, checked the layout across device sizes and used WordPress CMS for e-commerce product uploads and content publishing. The public Startup implementation includes navigation, pricing, forms and reusable page sections. [Startup project](https://github.com/Brammawaxanan/startup-3) · [Related implementation](https://github.com/Brammawaxanan/startup3_)

<details>
<summary><strong>More software and design projects</strong></summary>

| Project | Implementation |
| --- | --- |
| [CareNet](https://github.com/Brammawaxanan/final-carenet-website) | React, Spring Boot and MySQL platform for in-home care. Administrators can assign caregivers, track tasks, verify proof and review billing. |
| [EduTrack](https://github.com/KabiththananParan/it3030-paf-2026-smart-campus) | Group smart-campus project. My contribution was the ticket module for student requests, status changes and resolution tracking. |
| [Kid’s World](https://github.com/Brammawaxanan/Kids-World-Online-Store) | Java MVC clothing store with JSP, Servlets and MySQL, covering registration, browsing, carts, orders and administration. |
| [Hire Hub](https://github.com/Brammawaxanan/online-job-portal) | PHP job portal for employers posting vacancies and candidates managing profiles and applications. |
| SkyPass | Kotlin and XML Android flight-booking interface, from search and passenger details to boarding-pass confirmation. |
| [Portfolio](https://github.com/Brammawaxanan/portfolio) · [Portfolio 2.0](https://github.com/Brammawaxanan/portfolio2.0) | An HTML portfolio and its React/Vite successor, with MongoDB-backed contact APIs. |
| [Animated ASCII portrait](https://github.com/Brammawaxanan/animated-ASCII-portrait-main) | A JavaScript experiment in character-based portrait rendering. |

</details>

<a name="engineering-practice"></a>

<h2><img src="./assets/art/practice.svg" width="560" alt="Engineering practice"></h2>

### Machine learning workflow

<img src="./assets/profile/workflow.svg" width="590" alt="Iris workflow. Ingest Iris.csv, inspect pair plots and correlations, split and scale features, train an RBF SVM, evaluate per-class metrics, then export the model.">

I use pair plots to see which measurements separate the classes, and a confusion matrix to see which species the classifier confuses. For recommendation work, I inspect a different failure point first — whether the review and the place refer to the same location.

### Technical skills

| Practice | Tools and techniques |
| --- | --- |
| Machine learning | Python, Scikit-learn, SVM classification, feature engineering, scaling, train/test evaluation and confusion matrices |
| Data science | Pandas, NumPy, Matplotlib, Seaborn, exploratory analysis and visual performance reporting |
| Data engineering | SQL, MySQL, source cleaning, joins, quality checks and feature tables |
| Business intelligence | Microsoft Excel, VLOOKUP, pivot tables, advanced formulas, Power BI, SSAS and OLAP |
| Software development | Java, PHP, JavaScript, HTML5, CSS3, React, Tailwind CSS, WordPress and Figma |
| Development tools | Git, GitHub, VS Code and Jupyter Notebook |

<a name="experience"></a>

<h2><img src="./assets/art/trajectory.svg" width="560" alt="Career trajectory"></h2>

**Jul 2025 – Oct 2025 · GAOTek · Frontend Developer Intern · Remote**

Delivered responsive components from Figma with React and Tailwind CSS. Managed WordPress product uploads and publishing for the e-commerce platform. Cross-functional work, agile workflows and code reviews developed my UI/UX implementation and remote collaboration skills.

**Jan 2023 – Jun 2023 · CodeAlpha · ML Intern, project-based · Remote**

Built the Iris classification pipeline in Python with Scikit-learn and Pandas. The project covered ingestion, preprocessing, feature engineering, model training, evaluation and visual reporting.

**2020 – 2023 · Mayoora Construction · Data Entry Operator · Sri Lanka**

Maintained large volumes of records across construction projects. Structured workbooks, lookup functions and pivot tables supported regular project summaries. Over those three years, I maintained the records with zero reported data-accuracy issues.

### Education and credentials

| Qualification | Institution and focus |
| --- | --- |
| BSc Information Technology, Data Science specialisation · 2023 – Present | Sri Lanka Institute of Information Technology (SLIIT), expected 2027. Programming, databases, analytical thinking, networks, web and systems design. |
| Data Visualization with Advanced Excel | PwC Academy via Coursera. Practical training in charts, dashboards and advanced Excel analytics. |
| Advanced Certificate in English · 2022 | GANZ Academy, six months. Fluency, pronunciation, communication and written expression. |
| G.C.E. Advanced Level · 2017 – 2019 | R.K.M Sri Koneswara Hindu College. Information Technology, Physics and Chemistry. |

My 2024 portfolio also records three self-assessed achievements in web design, full-stack development and design tools, including Figma, Canva, DaVinci Resolve and MockFlow.

### Research interests and learning roadmap

I’m interested in how review-to-place matching affects recommendations, how model performance changes across validation splits, and how to communicate uncertainty to someone using a dashboard. These questions guide my next steps.

| Learning track | What I’m studying |
| --- | --- |
| Models and evaluation | Advanced algorithms, model tuning and MLOps. Neural networks, CNNs and RNNs with TensorFlow and PyTorch. |
| Data systems | Advanced SQL, ETL pipelines, data warehousing and distributed processing with PySpark. |
| Cloud and delivery | AWS S3 and Lambda, Google Cloud Platform (GCP) and BigQuery, FastAPI services and Streamlit applications. |
| Visual analytics | Power BI, Tableau and Plotly for exploring results and communicating patterns. |

## GitHub activity

<img src="./assets/profile/activity.svg" width="590" alt="GitHub activity for Brammawaxanan. An 84-day contribution calendar and repository counts by primary language. The dated values are also available in the data snapshot below.">

Each column covers seven days. Brighter cells indicate more contributions, with the brightest shade representing four or more. Language counts use each public repository’s primary language. GitHub Actions refreshes the calendar, repository count and stars daily. [Public repositories](https://github.com/Brammawaxanan?tab=repositories) · [Dated data snapshot](./data/activity.json) · [Refresh history](https://github.com/Brammawaxanan/Brammawaxanan/actions)

## Contact

I’m open to **AI/ML Engineer, Data Analyst and Data Engineer** opportunities, remote or in Sri Lanka. My longer-term goal is a Data Scientist role where I can work from raw data through model evaluation and explain the results to the people using them.

**Email** [sbwaxan@gmail.com](mailto:sbwaxan@gmail.com) · **Phone** [+94 761 764 440](tel:+94761764440)

**Professional links** [LinkedIn](https://linkedin.com/in/waxan) · [Portfolio](https://brammawaxanan14.vercel.app/) · [Original portfolio address (currently unreachable)](https://waxan.portfolio)

**GitHub** [Project repositories](https://github.com/Brammawaxanan) · [@waxan](https://github.com/waxan)

*“Data is the new oil — I’m the refinery.”*

<img src="./assets/profile/footer.svg" width="100%" alt="Waxan · Colombo, Sri Lanka">
