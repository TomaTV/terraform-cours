FROM python:3.12-bookworm

RUN apt-get update -y \
    \
    && curl -sL https://raw.githubusercontent.com/nvm-sh/nvm/v0.38.0/install.sh | bash - \
    && . ~/.bashrc \
    && nvm install 24 \
    && nvm use 24 \
    \
    && git clone https://github.com/tfutils/tfenv.git ~/.tfenv \
    && echo 'export PATH="$HOME/.tfenv/bin:$PATH"' >> ~/.bash_profile \
    && ln -s ~/.tfenv/bin/* /usr/local/bin \
    \
    && pip3 install boto3 python-lambda-local psycopg2 \
    && pip3 install flake8 flake8-use-fstring pep8-naming \
    && pip3 install coverage python-dotenv

WORKDIR /app
COPY . /app