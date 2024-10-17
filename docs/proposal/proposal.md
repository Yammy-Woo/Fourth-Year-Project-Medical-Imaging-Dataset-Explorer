# School of Computing &mdash; Year 4 Project Proposal Form

> Edit (then commit and push) this document to complete your proposal form.
> Make use of figures / diagrams where appropriate.
>
> Do not rename this file.

## SECTION A

|                     |                   |
|---------------------|-------------------|
|Project Title:       | Medical Imaging Dataset Explorer Web Application |
|Student 1 Name:      | Zara Purewal |
|Student 1 ID:        | 21404176 |
|Student 2 Name:      | Ho Yan Woo |
|Student 2 ID:        | 20110804 |
|Project Supervisor:  | Alessandra Mileo |

> Ensure that the Supervisor formally agrees to supervise your project; this is only recognised once the
> Supervisor assigns herself/himself via the project Dashboard.
>
> Project proposals without an assigned
> Supervisor will not be accepted for presentation to the Approval Panel.

## SECTION B

> Guidance: This document is expected to be approximately 3 pages in length, but it can exceed this page limit.
> It is also permissible to carry forward content from this proposal to your later documents (e.g. functional
> specification) as appropriate.
>
> Your proposal must include *at least* the following sections.


### Introduction

> Describe the general area covered by the project.

This proposal outlines a project to develop a Medical Imaging Query Application, which will enhance the exploration, retrieval, and viewing of medical imaging datasets, specifically focusing on NIfTI (.nii) and DICOM formats. These formats are the primary standards for medical imaging, used extensively in healthcare for storage and sharing. The application will provide a user-friendly, web-based platform for researchers, dataset curators, and potentially clinicians to query imaging data and view results directly within the interface. By enabling efficient and secure access to medical imaging data, the application will facilitate improved data analysis, accessibility, and curation for healthcare research and potentially clinical use.

### Outline

> Outline the proposed project.

The Medical Imaging Query Application is a web-based tool designed to provide seamless access to medical imaging datasets through an intuitive search interface. Users can filter and search for imaging data by specific criteria, such as patient demographics, scan type, date, or imaging modality. Additionally, the application offers data analysis features, allowing users to retrieve relevant information about the dataset, including the number of images, resolution ranges, and labeling details, as well as enabling web form and report generation. Users can also view retrieved medical images directly within the application, alongside associated metadata, and it supports both NIfTI and DICOM formats for broad compatibility with medical standards.

![Image](./images/ir.png)

The goal of the project is to make efficient searching of medical imaging databases. We want to achieve this by combining 3 tools.

- Form querying, instead of researchers manually searching through each image or only being able to refine their search using one attribute, we will provide a form they can query with. This form will have many fields that can be filled in order to narrow down what specifically the researcher is looking for. This form is based on API attributes from the Image database as well as combining key words from entity search.

- Entity recognition, we will use Named Entity Recognition (NER tool) to identify possible relevant entities associated with the image, whether that be by searching in an attached medical report or descriptions within the Dicom image. We then save associated entities to our Entity database for future querying.

- Entity ranking, when the user is presented with relevant keywords based on image retrieval, they will be prompted to rank them. This ranking is based on their clinical skills where they will deem the entity "very relevant",  "relevant" or "exclude/non-relevant". This ranking will then be sent back to the Entity Database so future queries to that image can be more relevant for future users.


### Background

> Where did the ideas come from?

The concept for this project arose from the growing demand within the healthcare and research sectors for tools that allow efficient and secure access to medical imaging data. Currently, researchers and healthcare professionals often face challenges in locating specific images from large datasets due to limited metadata filtering options and varying data formats. By providing a centralized, web-based platform to query NIfTI and DICOM images, this application will address these challenges, enabling users to access imaging data more effectively.

### Achievements

> What functions will the project provide? Who will the users be?

Our application will offer the following core functions:

- Metadata Extraction and Visualization: Extraction of dataset statistics, such as number of images, resolution ranges, and scan demographics, with visualizations presented directly within the application.

- Entity Extraction: Extraction of clinical entities from text-based reports associated with images, with visual overlays on image panels.

- Search and Filtering Capabilities: An advanced search form that enables users to filter medical imaging datasets, including patient information, scan parameters, and more.

- Image Viewing: Integrated image viewer that allows users to view NIfTI and DICOM images within the application, eliminating the need for external viewers.

- Accessibility: Facilitate dataset queries through both API and web interfaces, allowing users to access and interact with medical imaging data without needing to download the entire dataset.

- Data Analysis: Enable users to retrieve dataset information relevant to data analysis, such as the number of images, resolution ranges, types of labels, and class types per label. Additionally, support web forms and report generation based on the dataset. 

- Data Quality Assessment: Provide tools to assess data quality, such as querying for duplicates using similarity metrics to ensure dataset accuracy and completeness.

Our target users are:

- Healthcare Professionals: Physicians, radiologists, and other medical staff who need access to imaging data for clinical decision-making.
- Researchers: Medical researchers and data scientists who require access to imaging data for research and analysis.
- Dataset Curators: Dataset Curators who manage and validate medical imaging datasets, ensuring quality and completeness.
- Medical Educators: Educators and students within the medical field who need reference imaging data for learning and training purposes.

### Justification

> Why/when/where/how will it be useful?

The Medical Imaging Query Application will be valuable in various scenarios:

Why: Healthcare professionals and researchers require fast, reliable access to specific medical imaging data to make timely clinical decisions and conduct research. Current methods can be time-consuming and inefficient, especially when large datasets are involved.

When: The application will be useful during clinical consultations, research data retrieval, and educational scenarios where quick and accurate access to specific imaging data is necessary.

Where: The application will serve hospitals, research institutions, and educational facilities, where medical imaging data is often used but not always easily accessible.

How: By providing a web-based platform, the application will make it possible for users to access imaging data remotely, on-demand, and with ease. Its intuitive design and metadata-based search capabilities will reduce time spent searching for relevant images, ultimately enhancing productivity and supporting better outcomes in clinical and research contexts.

### Programming language(s)

> List the proposed language(s) to be used.
- JavaScript
- TypeScript
- Python

### Programming tools / Tech stack

> Describe the compiler, database, web server, etc., and any other software tools you plan to use.

Medical Imaging:
- OHIF Viewer

DICOM server:
- Orthanc

Software Development:
- React
- Django

### Hardware

> Describe any non-standard hardware components which will be required.

### Learning Challenges

> List the main new things (technologies, languages, tools, etc) that you will have to learn.

- Medical Imaging: Handling DICOM and NIfTI formats, focusing on image processing and metadata extraction.
- User Testing: Collaborate with domain experts to validate and refine the application’s functionality.
- UI/UX Design: Design an accessible and intuitive dataset explorer interface for a diverse user base, including clinicians, researchers, and dataset curators.
- OHIF Viewer Integration: Understanding the OHIF Viewer’s architecture and customizing it to meet application requirements.

### Breakdown of work

> Clearly identify who will undertake which parts of the project.
>
> It must be clear from the explanation of this breakdown of work both that each student is responsible for
> separate, clearly-defined tasks, and that those responsibilities substantially cover all of the work required
> for the project.

#### Student 1

> *Student 1 should complete this section.*

- Use of NER tool to extract entities
- User testing
- Find suitable medical datasets/API’s to base queries on
- User registration
- User annotation (of bound boxes) mapped back to DB
- User ranking of concepts
- Extracting quality statistics from DB i.e. image resolution, duplicate images

#### Student 2

> *Student 2 should complete this section.*

- Find suitable medical datasets/API’s to base queries on
- Form creation and UI based on API (whether that's static or dynamic)
- Implementing OHIF image viewer
- Draw bound boxes & annotate
- Filter down fields within API to simplify form
