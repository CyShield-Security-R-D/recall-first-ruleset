// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <stdlib.h>

void bad1()
{
	BarObj *ptr = new BarObj()

		// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
		free(ptr);
}

void good1()
{
	BarObj *ptr = new BarObj()

		// ok: vygl.cpp.security.mismatched-memory-management-cpp
		delete ptr;
}

class A
{
	void bad2();
	void good2();
};

void A::bad2()
{
	int *ptr;
	ptr = (int *)malloc(sizeof(int));

	// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
	delete ptr;
}

void A::good2()
{
	int *ptr;
	ptr = (int *)malloc(sizeof(int));

	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	free(ptr);
}

class B
{
	void bad3(bool);
	void good3();
};

void B::bad3(bool heap)
{
	int localArray[2] = {11, 22};
	int *p = localArray;

	if (heap)
	{
		p = new int[2];
	}

	// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
	delete[] p;
}

void B::good3()
{
	int localArray[2] = {11, 22};
	int *p = localArray;

	p = new (std::nothrow) int[2];

	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete[] p;
}

struct Node { char *name; int *vals; };

void good_member(Node *n)
{
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	free(n->name);
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete[] n->vals;
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete n;
}

void good_param(char *owned, Node *node)
{
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	free(owned);
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete node;
}

void good_decl_init(size_t len)
{
	char *msg = (char *)malloc(len);
	int *arr = new int[len];
	std::string *s = new std::string("x");
	int *nt = new (std::nothrow) int[4];

	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	free(msg);
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete[] arr;
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete s;
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete[] nt;
}

void bad_new_array_delete(size_t len)
{
	int *arr = new int[len];

	// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
	delete arr;
}

void bad_new_delete_array()
{
	std::string *s = new std::string("x");

	// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
	delete[] s;
}

void bad_malloc_delete_array(size_t len)
{
	char *buf = (char *)malloc(len);

	// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
	delete[] buf;
}

void bad_new_array_free(size_t len)
{
	char *buf = new char[len];

	// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
	free(buf);
}

int main()
{
	printf("Hello, World!");
	return 0;
}

struct Blob { int a; };

void bad_cast_wrapped_malloc()
{
	char *s = static_cast<char *>(malloc(10));

	// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
	delete s;
}

void good_repointed_between_families()
{
	Blob *p = new Blob;
	delete p;
	p = (Blob *)malloc(sizeof(Blob));
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	free(p);

	char *m = (char *)malloc(4);
	free(m);
	m = new char[4];
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete[] m;

	int *a = new int[3];
	delete[] a;
	a = new int;
	// ok: vygl.cpp.security.mismatched-memory-management-cpp
	delete a;
}

void bad_array_assigned_then_scalar_delete()
{
	int *x;
	x = new int[4];
	// ruleid: vygl.cpp.security.mismatched-memory-management-cpp
	delete x;
}
