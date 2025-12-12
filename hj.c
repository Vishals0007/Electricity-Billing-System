#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_USERS 100

typedef struct Node {
    int vertex;
    struct Node* next;
} Node;

typedef struct Graph {
    int numVertices;
    char* usernames[MAX_USERS]; // Store usernames
    Node* adjLists[MAX_USERS];
} Graph;

// ------------------- Graph Functions --------------------

Graph* createGraph() {
    Graph* graph = (Graph*)malloc(sizeof(Graph));
    graph->numVertices = 0;
    for (int i = 0; i < MAX_USERS; i++) {
        graph->adjLists[i] = NULL;
        graph->usernames[i] = NULL;
    }
    return graph;
}

int getUserIndex(Graph* graph, const char* name) {
    for (int i = 0; i < graph->numVertices; i++) {
        if (strcmp(graph->usernames[i], name) == 0)
            return i;
    }
    return -1;
}

void addUser(Graph* graph, const char* name) {
    if (graph->numVertices >= MAX_USERS) {
        printf("Maximum user limit reached.\n");
        return;
    }
    if (getUserIndex(graph, name) != -1) {
        printf("User already exists.\n");
        return;
    }

    graph->usernames[graph->numVertices] = strdup(name);
    graph->numVertices++;
    printf("User '%s' added successfully.\n", name);
}

Node* createNode(int v) {
    Node* newNode = malloc(sizeof(Node));
    newNode->vertex = v;
    newNode->next = NULL;
    return newNode;
}

void addFriendship(Graph* graph, const char* name1, const char* name2) {
    int idx1 = getUserIndex(graph, name1);
    int idx2 = getUserIndex(graph, name2);

    if (idx1 == -1 || idx2 == -1) {
        printf("One or both users not found.\n");
        return;
    }

    Node* node = createNode(idx2);
    node->next = graph->adjLists[idx1];
    graph->adjLists[idx1] = node;

    node = createNode(idx1);
    node->next = graph->adjLists[idx2];
    graph->adjLists[idx2] = node;

    printf("Friendship added between '%s' and '%s'.\n", name1, name2);
}

int isDirectFriend(Graph* graph, int user, int other) {
    Node* temp = graph->adjLists[user];
    while (temp) {
        if (temp->vertex == other)
            return 1;
        temp = temp->next;
    }
    return 0;
}

void suggestFriends(Graph* graph, const char* username) {
    int user = getUserIndex(graph, username);
    if (user == -1) {
        printf("User not found.\n");
        return;
    }

    int mutual[MAX_USERS] = {0};
    Node* temp = graph->adjLists[user];

    while (temp) {
        int friend = temp->vertex;
        Node* friendList = graph->adjLists[friend];

        while (friendList) {
            int potential = friendList->vertex;

            if (potential != user && !isDirectFriend(graph, user, potential)) {
                mutual[potential]++;
            }
            friendList = friendList->next;
        }

        temp = temp->next;
    }

    printf("\nFriend suggestions for '%s':\n", username);
    int found = 0;
    for (int i = 0; i < graph->numVertices; i++) {
        if (mutual[i] > 0) {
            printf("  %s (Mutual Friends: %d)\n", graph->usernames[i], mutual[i]);
            found = 1;
        }
    }

    if (!found)
        printf("  No suggestions available.\n");
}

// ---------------------- Menu System -----------------------

void menu() {
    printf("\n--- Social Network Friend Suggestion Tool ---\n");
    printf("1. Add User\n");
    printf("2. Add Friendship\n");
    printf("3. Suggest Friends\n");
    printf("4. Show Users\n");
    printf("5. Exit\n");
    printf("---------------------------------------------\n");
}

void showUsers(Graph* graph) {
    printf("\nCurrent Users:\n");
    for (int i = 0; i < graph->numVertices; i++) {
        printf("  %s\n", graph->usernames[i]);
    }
}

int main() {
    Graph* graph = createGraph();
    int choice;
    char name1[50], name2[50];

    while (1) {
        menu();
        printf("Enter your choice: ");
        scanf("%d", &choice);
        getchar(); // consume newline

        switch (choice) {
            case 1:
                printf("Enter username: ");
                fgets(name1, sizeof(name1), stdin);
                name1[strcspn(name1, "\n")] = 0;
                addUser(graph, name1);
                break;

            case 2:
                printf("Enter first username: ");
                fgets(name1, sizeof(name1), stdin);
                name1[strcspn(name1, "\n")] = 0;

                printf("Enter second username: ");
                fgets(name2, sizeof(name2), stdin);
                name2[strcspn(name2, "\n")] = 0;

                addFriendship(graph, name1, name2);
                break;

            case 3:
                printf("Enter username for suggestions: ");
                fgets(name1, sizeof(name1), stdin);
                name1[strcspn(name1, "\n")] = 0;
                suggestFriends(graph, name1);
                break;

            case 4:
                showUsers(graph);
                break;

            case 5:
                printf("Exiting...\n");
                exit(0);

            default:
                printf("Invalid choice. Try again.\n");
        }
    }

    return 0;
}