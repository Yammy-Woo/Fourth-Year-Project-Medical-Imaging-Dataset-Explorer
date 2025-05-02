Access MedExplorer at this url - http://167.99.43.179:3000/

You need to clone or pull the OHIF submodule to access the files in the folder:  
https://github.com/wooh2/OHIF.git

* How to pull a git submodule: https://gist.github.com/gitaarik/8735255

To run the app, follow the instructions here to run the frontend:
https://docs.ohif.org/configuration/dataSources/dicom-web

```
# Runs orthanc so long as window remains open
yarn run orthanc:up

# If you haven't already, enable yarn workspaces
yarn config set workspaces-experimental true

# Restore dependencies
yarn install

# Run our dev command, but with the local orthanc config
yarn run dev:orthanc

```

Run the backend to access the ChatBot. Be careful when testing since each request cost a little money.

The scripts of the chatbot are:
- src/OHIF/platform/ui/src/components/ChatBot/ChatBot.tsx
- src/backend/app/scripts/callGPT.py
- src/OHIF/platform/ui/src/tailwind.css
- src/backend/app/scripts/instruction.txt