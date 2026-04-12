import os
import sys
import tarfile
import urllib.request
import io

def pull_autograder(studioName):
    repo = "PublicAutograders"
    targetDirectory = "Studios"
    url = f"https://github.com/CSCI128/{repo}/tarball/main"

    print(f"Downloading {studioName}...")

    if (not os.path.exists(targetDirectory)):
        os.makedirs(targetDirectory)

    try:
        with urllib.request.urlopen(url) as response:
            with tarfile.open(fileobj=io.BytesIO(response.read()), mode="r:gz") as tar:
                membersToExtract = []
                for member in tar.getmembers():
                    parts = member.name.split('/')
                    if ((len(parts) > 1) and (parts[1] == studioName)):
                        member.name = "/".join(parts[1:])
                        membersToExtract.append(member)

                if (not membersToExtract):
                    print(f"Error: Could not find folder `{studioName}` in the repository.")
                    return

                tar.extractall(path=targetDirectory, members=membersToExtract)

        final_path = os.path.join(targetDirectory, studioName)
        if (os.path.isdir(final_path)):
            print(f"Success! Contents of {studioName}:")
            for item in os.listdir(final_path):
                print(f"  {item}")
        else:
            print(f"Error: Extraction failed for '{studioName}'.")

    except Exception as e:
        print(f"An error occurred: {e}")

if (__name__ == "__main__"):
    if len(sys.argv) != 2:
        print("Usage: python pullAutograders.py <Studio Name>")
        print("Example: python pullAutograders.py Studio1")
    else:
        pull_autograder(sys.argv[1])