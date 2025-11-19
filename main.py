import random

def evaluate(subset):
    return random.uniform(0.0, 100.0)


def forward_selection(num_features):
    currset = []
    bestset = []
    bestacc = evaluate(currset)
    print(f'Using no features and "random" evaluation, '
          f'I get an accuracy of {bestacc:.1f}%.\n')
    print("Beginning search.\n")
    for level in range(1, num_features + 1):
        feature_to_add = None
        best_so_far_acc = -1.0

        for feature in range(1, num_features + 1):
            if feature not in currset:
                temp = currset + [feature]
                temp_str = "{" + ",".join(str(f) for f in temp) + "}"
                acc = evaluate(temp)
                print(f"    Using feature(s) {temp_str} accuracy is {acc:.1f}%.")
                if acc > best_so_far_acc:
                    best_so_far_acc = acc
                    feature_to_add = feature

        currset.append(feature_to_add)
        curr_str = "{" + ",".join(str(f) for f in currset) + "}"

        print(f"\nFeature set {curr_str} was best, "
              f"accuracy is {best_so_far_acc:.1f}%.\n")
        
        if best_so_far_acc > bestacc:
            bestacc = best_so_far_acc
            bestset = currset.copy()
        else:
            print("(Warning, Accuracy has decreased!)\n")

    best_str = "{" + ",".join(str(f) for f in bestset) + "}"
    print("Finished search!! The best feature subset is "f"{best_str}, which has an accuracy of {bestacc:.1f}%.")


def main():
    random.seed()  
    print("Welcome to Our Feature Selection Algorithm.\n")
    print("Please enter total number of features: ")
    num_features = int(input())
    print()
    print("Forward Selection:\n")
    forward_selection(num_features)


if __name__ == "__main__":
    main()
