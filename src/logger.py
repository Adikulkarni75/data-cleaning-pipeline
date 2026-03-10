def save_log(log_messages, path):

    with open(path, "w") as f:
        for line in log_messages:
            f.write(line + "\n")